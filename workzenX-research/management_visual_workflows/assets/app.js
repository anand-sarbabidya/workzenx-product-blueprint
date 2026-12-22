(function () {
  const data = window.WZ;
  const view = document.getElementById("view");
  const tree = document.getElementById("tree");
  const search = document.getElementById("search");

  function esc(value) {
    return String(value == null ? "" : value)
      .replace(/&/g, "&amp;")
      .replace(/</g, "&lt;")
      .replace(/>/g, "&gt;")
      .replace(/"/g, "&quot;");
  }

  function link(hash, label) {
    return '<a href="' + hash + '">' + esc(label) + "</a>";
  }

  function byId(list, key, id) {
    return list.find(function (item) { return item[key] === id; });
  }

  function renderTree() {
    const parts = [
      '<button class="navitem" data-hash="#/">Master end-to-end business flow</button>',
      '<button class="navitem" data-hash="#/overview">Overview</button>',
      '<button class="navitem" data-hash="#/model">Multi-business operating model</button>',
      '<button class="navitem" data-hash="#/engine">Shared workflow engine</button>',
      '<button class="navitem" data-hash="#/scenarios">Priority scenarios</button>',
      '<button class="navitem" data-hash="#/workflows">All workflows</button>',
      '<button class="navitem" data-hash="#/dependencies">Dependencies</button>'
    ];
    data.domains.forEach(function (domain) {
      parts.push("<details><summary>" + esc(domain.domain_id + " " + domain.domain_name) + "</summary>");
      parts.push('<button class="navitem" data-hash="#/domain/' + domain.domain_id + '">Open domain</button>');
      data.modules.filter(function (mod) { return mod.domain_id === domain.domain_id; }).forEach(function (mod) {
        parts.push("<details><summary>" + esc(mod.module_id + " " + mod.module_name) + "</summary>");
        parts.push('<button class="navitem" data-hash="#/module/' + mod.module_id + '">Open module</button>');
        data.submodules.filter(function (sub) { return sub.module_id === mod.module_id; }).forEach(function (sub) {
          parts.push('<button class="navitem" data-hash="#/submodule/' + sub.submodule_id + '">' + esc(sub.submodule_id + " " + sub.submodule_name) + "</button>");
        });
        parts.push("</details>");
      });
      parts.push("</details>");
    });
    tree.innerHTML = parts.join("");
    tree.querySelectorAll("[data-hash]").forEach(function (button) {
      button.addEventListener("click", function () { location.hash = button.getAttribute("data-hash"); });
    });
  }

  function diagramBlock(id, title) {
    const src = "diagrams/svg/" + id + ".svg";
    return (
      '<section class="card" data-diagram="' + esc(id) + '">' +
      "<h3>" + esc(title) + "</h3>" +
      '<div class="diagram-toolbar">' +
      '<button type="button" data-zoom="in">Zoom in</button>' +
      '<button type="button" data-zoom="out">Zoom out</button>' +
      '<button type="button" data-zoom="reset">Reset zoom</button>' +
      '<button type="button" data-full="1">Fullscreen</button>' +
      "</div>" +
      '<div class="diagram-frame" tabindex="0"><img alt="' + esc(title) + '" src="' + src + '" data-scale="1"></div>' +
      '<p class="meta">Editable source: ' + link("diagrams/sources/" + id + ".mmd", id + ".mmd") + "</p>" +
      "</section>"
    );
  }

  function bindDiagrams(root) {
    root.querySelectorAll("[data-diagram]").forEach(function (section) {
      const frame = section.querySelector(".diagram-frame");
      const image = section.querySelector("img");
      function apply(scale) {
        image.setAttribute("data-scale", String(scale));
        image.style.width = Math.round(scale * 100) + "%";
      }
      section.querySelector('[data-zoom="in"]').addEventListener("click", function () {
        apply(Math.min(3, Number(image.getAttribute("data-scale")) + 0.2));
      });
      section.querySelector('[data-zoom="out"]').addEventListener("click", function () {
        apply(Math.max(0.4, Number(image.getAttribute("data-scale")) - 0.2));
      });
      section.querySelector('[data-zoom="reset"]').addEventListener("click", function () { apply(1); });
      section.querySelector("[data-full]").addEventListener("click", function () {
        if (frame.requestFullscreen) frame.requestFullscreen();
      });
    });
  }

  function links(kind, ids) {
    return ids.map(function (id) {
      if (kind === "module") return link("#/module/" + id, id);
      if (kind === "workflow") return link("#/workflow/" + id, id);
      if (kind === "scenario") return link("#/scenario/" + id, "Scenario " + id);
      return esc(id);
    }).join(", ");
  }

  function pathCard(path) {
    let html = '<article class="card"><h2>' + esc(path.title) + "</h2><p>" + esc(path.summary) + "</p><ol>";
    path.steps.forEach(function (step) { html += "<li>" + esc(step) + "</li>"; });
    html += "</ol><p><strong>Modules.</strong> " + links("module", path.modules) + "</p>";
    html += "<p><strong>Workflows.</strong> " + links("workflow", path.workflows) + "</p>";
    html += "<p><strong>Priority scenarios.</strong> " + links("scenario", path.scenarios) + "</p></article>";
    return html;
  }

  function masterFlow() {
    const flow = data.master_flow;
    let html = "<h1>" + esc(flow.title) + "</h1>";
    html += '<p class="lede"><span class="pill">' + esc(flow.level) + "</span> " + esc(flow.start) + "</p>";
    html += "<p>" + esc(flow.end) + "</p>";
    html += "<p>" + esc(flow.scope) + "</p>";
    html += diagramBlock("MASTER-FLOW", "Level 0 business flow");
    html += '<ol class="flow">';
    flow.stages.forEach(function (stage, index) {
      html += '<li class="card" id="stage-' + esc(stage.id) + '">';
      html += "<h2>" + link("#/stage/" + stage.id, (index + 1) + ". " + stage.name) + "</h2>";
      html += "<p>" + esc(stage.summary) + "</p>";
      html += "<p><strong>Module specifications.</strong> " + links("module", stage.modules) + "</p>";
      html += "<p><strong>Workflows.</strong> " + links("workflow", stage.workflows) + "</p>";
      html += "<p><strong>Priority scenarios.</strong> " + links("scenario", stage.scenarios) + "</p>";
      html += "</li>";
    });
    html += "</ol>";
    html += "<h2>Customer paths</h2>";
    html += '<p class="lede">Both paths start at onboarding and end each cycle at reporting and audit. They differ in how many business modules the customer activates.</p>';
    html += '<div class="two">' + pathCard(flow.standalone) + pathCard(flow.integrated) + "</div>";
    html += diagramBlock("MASTER-STANDALONE", "Standalone module customer");
    html += diagramBlock("MASTER-INTEGRATED", "Integrated-suite customer");
    return html;
  }

  function stagePage(id) {
    const stage = data.master_flow.stages.find(function (item) { return item.id === id; });
    if (!stage) return missing(id);
    const index = data.master_flow.stages.findIndex(function (item) { return item.id === id; });
    const prev = data.master_flow.stages[index - 1];
    const next = data.master_flow.stages[index + 1];
    let html = '<p><a href="#/">Master End-to-End Business Flow</a></p>';
    html += "<h1>" + esc((index + 1) + ". " + stage.name) + "</h1>";
    html += "<p>" + esc(stage.summary) + "</p>";
    html += "<h2>Module specifications</h2><ul class=\"clean\">";
    stage.modules.forEach(function (moduleId) {
      const mod = byId(data.modules, "module_id", moduleId);
      html += "<li>" + link("#/module/" + moduleId, moduleId + (mod ? " " + mod.module_name : "")) + "</li>";
    });
    html += "</ul><h2>Workflows</h2><ul class=\"clean\">";
    stage.workflows.forEach(function (workflowId) {
      const wf = byId(data.workflows, "workflow_id", workflowId);
      html += "<li>" + link("#/workflow/" + workflowId, workflowId + (wf ? " " + wf.workflow_name : "")) + "</li>";
    });
    html += "</ul><h2>Priority scenarios</h2><ul class=\"clean\">";
    stage.scenarios.forEach(function (scenarioId) {
      const scenario = data.scenarios.find(function (item) { return item.id === scenarioId; });
      html += "<li>" + link("#/scenario/" + scenarioId, "Scenario " + scenarioId + (scenario ? ". " + scenario.title : "")) + "</li>";
    });
    html += "</ul><div class=\"pager\">";
    html += prev ? link("#/stage/" + prev.id, "Previous: " + prev.name) : "<span></span>";
    html += next ? link("#/stage/" + next.id, "Next: " + next.name) : link("#/", "Back to the master flow");
    html += "</div>";
    return html;
  }

  function listOrNote(items, empty) {
    if (!items || !items.length) return "<p>" + esc(empty) + "</p>";
    return "<ul class=\"clean\">" + items.map(function (item) { return "<li>" + esc(item) + "</li>"; }).join("") + "</ul>";
  }

  function home() {
    return (
      "<h1>Management visual workflow knowledge base</h1>" +
      '<p class="lede">This presentation uses the corrected Phase 4 and Phase 5 baseline. It covers ' +
      data.counts.domains + " domains, " + data.counts.modules + " modules, " + data.counts.submodules +
      " submodules, " + data.counts.features + " features, and " + data.counts.workflows +
      " workflows. Start with the multi-business operating model, then drill into a domain.</p>" +
      '<div class="grid">' +
      card("#/model", "Multi-business operating model", "Highest presentation priority") +
      card("#/engine", "Shared workflow engine", "Definition lifecycle kept separate from instances") +
      card("#/ecosystem", "Master ecosystem", "Progressive drill-down") +
      card("#/scenarios", "Priority scenarios A to N", "Required, optional, and unresolved steps") +
      "</div>" +
      diagramBlock("ECO-OVERVIEW", "Ecosystem overview by domain")
    );
  }

  function card(hash, title, note) {
    return '<article class="card"><h3>' + link(hash, title) + '</h3><p class="meta">' + esc(note) + "</p></article>";
  }

  function ecosystem() {
    let html = "<h1>Master ecosystem</h1><p class=\"lede\">Open a domain to see its modules. Shared platform services are listed separately from business modules. No customer is required to buy Hotel PMS.</p>";
    html += diagramBlock("ECO-OVERVIEW", "Domains");
    html += '<div class="grid">';
    data.domains.forEach(function (domain) {
      const mods = data.modules.filter(function (mod) { return mod.domain_id === domain.domain_id; });
      html += '<article class="card"><h3>' + link("#/domain/" + domain.domain_id, domain.domain_id + " " + domain.domain_name) + "</h3>";
      html += '<p class="meta">' + mods.length + " modules</p><p>" + esc(domain.definition) + "</p></article>";
    });
    html += "</div><h2>Industry solution bundles</h2><p class=\"meta\">Provisional commercial view. Bundles do not change functional ownership.</p><ul class=\"clean\">";
    data.bundles.forEach(function (bundle) {
      html += "<li><strong>" + esc(bundle.id + " " + bundle.name) + "</strong>: " + esc(bundle.members.join(", ")) + "</li>";
    });
    html += "</ul><h2>Standalone commercial candidates</h2><ul class=\"clean\">";
    data.modules.filter(function (mod) { return mod.standalone_viability_status === "viable_standalone_candidate"; }).forEach(function (mod) {
      html += "<li>" + link("#/module/" + mod.module_id, mod.module_id + " " + mod.module_name) + "</li>";
    });
    html += "</ul>";
    return html;
  }

  function domainPage(id) {
    const domain = byId(data.domains, "domain_id", id);
    if (!domain) return missing(id);
    let html = "<h1>" + esc(domain.domain_id + " " + domain.domain_name) + "</h1><p>" + esc(domain.definition) + "</p>";
    html += diagramBlock(id, domain.domain_name);
    html += '<div class="grid">';
    data.modules.filter(function (mod) { return mod.domain_id === id; }).forEach(function (mod) {
      html += '<article class="card"><h3>' + link("#/module/" + mod.module_id, mod.module_id + " " + mod.module_name) + "</h3>";
      html += '<p><span class="pill">' + esc(mod.functional_placement) + '</span><span class="pill">' + esc(mod.standalone_viability_status) + "</span></p>";
      html += '<p class="meta">' + esc(mod.applicability) + "</p></article>";
    });
    html += "</div>";
    return html;
  }

  function modulePage(id) {
    const mod = byId(data.modules, "module_id", id);
    if (!mod) return missing(id);
    const subs = data.submodules.filter(function (sub) { return sub.module_id === id; });
    const feats = data.features.filter(function (feat) { return feat.canonical_owner === id; });
    const wfs = data.workflows.filter(function (wf) { return wf.module_id === id; });
    const deps = data.dependencies.filter(function (dep) { return dep.module_id === id; });
    let html = "<h1>" + esc(mod.module_id + " " + mod.module_name) + "</h1>";
    html += '<p><span class="pill">' + esc(mod.functional_placement) + '</span><span class="pill warn">Draft</span></p>';
    html += "<p>" + esc(mod.purpose) + "</p>";
    html += "<p><strong>Applicability.</strong> " + esc(mod.applicability) + ". Standalone status: " + esc(mod.standalone_viability_status) + ".</p>";
    html += "<p><strong>Standalone operation.</strong> " + esc(mod.standalone) + "</p>";
    html += "<h2>Actors</h2><p>" + esc(mod.actors || "Actors are named on the related workflows.") + "</p>";
    html += diagramBlock(id, mod.module_name + " structure");
    html += "<h2>Submodules</h2><ul class=\"clean\">";
    subs.forEach(function (sub) {
      html += "<li>" + link("#/submodule/" + sub.submodule_id, sub.submodule_id + " " + sub.submodule_name) + "</li>";
    });
    html += "</ul><h2>Features</h2><ul class=\"clean\">";
    feats.forEach(function (feat) {
      html += "<li>" + esc(feat.feature_id + " " + feat.feature_name) + ' <span class="pill">' + esc(feat.verification_status) + "</span></li>";
    });
    html += "</ul><h2>Operational workflows</h2><ul class=\"clean\">";
    wfs.forEach(function (wf) {
      html += "<li>" + link("#/workflow/" + wf.workflow_id, wf.workflow_id + " " + wf.workflow_name) + "</li>";
    });
    html += "</ul><h2>Use cases</h2><ul class=\"clean\">";
    data.use_cases.filter(function (uc) { return uc.module_id === id; }).forEach(function (uc) {
      html += "<li>" + link("#/usecase/" + uc.use_case_id, uc.use_case_id + " " + uc.use_case_name) + "</li>";
    });
    html += "</ul><h2>Dependencies</h2><table><thead><tr><th>ID</th><th>Depends on</th><th>Type</th><th>If absent</th></tr></thead><tbody>";
    deps.forEach(function (dep) {
      html += "<tr><td>" + esc(dep.dependency_id) + "</td><td>" + link("#/module/" + dep.depends_on_id, dep.depends_on_id) + "</td><td>" + esc(dep.dependency_type) + "</td><td>" + esc(dep.fallback_if_absent) + "</td></tr>";
    });
    html += "</tbody></table><h2>Outstanding functional decisions</h2><p>" + esc(mod.unresolved || "See the module specification. MBD-001 through MBD-010 remain proposed.") + "</p>";
    html += "<p class=\"meta\">Integration opportunities are the optional dependencies above. Required shared platform services are not optional business modules.</p>";
    return html;
  }

  function submodulePage(id) {
    const sub = byId(data.submodules, "submodule_id", id);
    if (!sub) return missing(id);
    const feats = data.features.filter(function (feat) { return feat.submodule_id === id; });
    const wfs = data.workflows.filter(function (wf) { return wf.submodule_id === id; });
    const rules = data.rules.filter(function (rule) { return rule.owner_id === id; });
    let html = "<h1>" + esc(sub.submodule_id + " " + sub.submodule_name) + "</h1>";
    html += "<p>Parent module: " + link("#/module/" + sub.module_id, sub.module_id) + "</p>";
    html += diagramBlock(id, sub.submodule_name);
    html += "<h2>Features</h2><ul class=\"clean\">";
    feats.forEach(function (feat) {
      const reqs = data.requirements.filter(function (req) { return req.feature_id === feat.feature_id; });
      html += "<li>" + esc(feat.feature_id + " " + feat.feature_name);
      reqs.forEach(function (req) {
        html += " — " + link("#/requirement/" + req.requirement_id, req.requirement_id);
      });
      html += "</li>";
    });
    html += "</ul><h2>Workflows</h2><ul class=\"clean\">";
    wfs.forEach(function (wf) {
      html += "<li>" + link("#/workflow/" + wf.workflow_id, wf.workflow_id + " " + wf.workflow_name) + "</li>";
    });
    html += "</ul><h2>Business rules</h2><ul class=\"clean\">";
    rules.forEach(function (rule) {
      html += "<li>" + esc(rule.rule_id + " (" + rule.rule_type + "): " + rule.rule_name) + "</li>";
    });
    html += "</ul>";
    return html;
  }

  function workflowList() {
    return (
      "<h1>Workflows</h1>" +
      '<div class="filters">' +
      '<label>Type <select id="type-filter"><option value="">All types</option>' +
      data.workflow_types.map(function (type) { return '<option value="' + esc(type) + '">' + esc(type) + "</option>"; }).join("") +
      "</select></label>" +
      '<label>Industry <select id="industry-filter"><option value="">All industries</option><option value="hospitality">Hospitality domains</option><option value="horizontal">Horizontal and shared</option></select></label>' +
      '<label>Standalone <select id="standalone-filter"><option value="">All modules</option><option value="viable_standalone_candidate">Standalone candidates</option></select></label>' +
      "</div><div id=\"wf-results\"></div>"
    );
  }

  function paintWorkflows() {
    const type = (document.getElementById("type-filter") || {}).value || "";
    const industry = (document.getElementById("industry-filter") || {}).value || "";
    const standalone = (document.getElementById("standalone-filter") || {}).value || "";
    const hospitality = { "DOM-01": 1, "DOM-02": 1, "DOM-03": 1, "DOM-04": 1, "DOM-09": 1 };
    const rows = data.workflows.filter(function (wf) {
      const mod = byId(data.modules, "module_id", wf.module_id) || {};
      if (type && wf.workflow_type !== type) return false;
      if (standalone && mod.standalone_viability_status !== standalone) return false;
      if (industry === "hospitality" && !hospitality[mod.domain_id]) return false;
      if (industry === "horizontal" && hospitality[mod.domain_id]) return false;
      return true;
    });
    const box = document.getElementById("wf-results");
    box.innerHTML = "<p class=\"meta\">" + rows.length + " workflows</p><ul class=\"clean\">" + rows.map(function (wf) {
      return "<li>" + link("#/workflow/" + wf.workflow_id, wf.workflow_id + " " + wf.workflow_name) + ' <span class="pill">' + esc(wf.workflow_type) + "</span></li>";
    }).join("") + "</ul>";
  }

  function workflowPage(id) {
    const wf = byId(data.workflows, "workflow_id", id);
    if (!wf) return missing(id);
    const index = data.workflows.findIndex(function (item) { return item.workflow_id === id; });
    const prev = data.workflows[index - 1];
    const next = data.workflows[index + 1];
    let html = '<div class="pager">';
    html += prev ? link("#/workflow/" + prev.workflow_id, "Previous " + prev.workflow_id) : "<span></span>";
    html += next ? link("#/workflow/" + next.workflow_id, "Next " + next.workflow_id) : "<span></span>";
    html += "</div>";
    html += "<h1>" + esc(wf.workflow_id + " " + wf.workflow_name) + "</h1>";
    html += '<p><span class="pill warn">Draft</span><span class="pill">' + esc(wf.workflow_type) + "</span></p>";
    html += "<p>" + esc(wf.objective) + "</p>";
    html += "<h2>Workflow contract</h2>";
    html += "<p><strong>Start event.</strong> " + esc(wf.start_event || "No start event is named in this draft.") + "</p>";
    html += "<p><strong>Preconditions.</strong> " + esc(wf.preconditions || "No precondition is named in this draft.") + "</p>";
    html += "<p><strong>Actors.</strong> " + esc(wf.actors || "No actor is named in this draft.") + "</p>";
    html += "<h3>Operational steps</h3>" + listOrNote(wf.operational_steps, "No operational step is named in this draft.");
    html += "<p><strong>Decisions.</strong> " + esc(wf.decisions || "No decision is named in this draft.") + "</p>";
    html += "<p><strong>Successful end condition.</strong> " + esc(wf.successful_end || "No successful end condition is named in this draft.") + "</p>";
    html += "<p><strong>Alternative end conditions.</strong> " + esc(wf.alternative_ends || "No alternative end condition is named in this draft.") + "</p>";
    html += "<p><strong>Output.</strong> " + esc(wf.output || "No output is named in this draft.") + "</p>";
    html += "<p><strong>Next connected workflow.</strong> ";
    if (wf.next_workflows && wf.next_workflows.length) {
      html += wf.next_workflows.map(function (workflowId) {
        const nextWf = byId(data.workflows, "workflow_id", workflowId);
        return link("#/workflow/" + workflowId, workflowId + (nextWf ? " " + nextWf.workflow_name : ""));
      }).join(", ");
    } else {
      html += "No next workflow is named in this draft.";
    }
    html += "</p>";
    html += "<p>Module " + link("#/module/" + wf.module_id, wf.module_id);
    if (wf.submodule_id) html += " · Submodule " + link("#/submodule/" + wf.submodule_id, wf.submodule_id);
    html += "</p>";
    html += '<div class="tabs" role="tablist">';
    ["flowchart", "swimlane", "state"].forEach(function (kind, i) {
      html += '<button type="button" data-kind="' + kind + '" aria-selected="' + (i === 0 ? "true" : "false") + '">' + kind + "</button>";
    });
    html += "</div>";
    html += '<div id="wf-diagram">' + diagramBlock(wf.workflow_id + "-flowchart", wf.workflow_id + " flowchart") + "</div>";
    html += "<h2>Related requirements</h2><ul class=\"clean\">";
    wf.requirements.forEach(function (reqId) {
      html += "<li>" + link("#/requirement/" + reqId, reqId) + "</li>";
    });
    html += "</ul><h2>Related use cases</h2><ul class=\"clean\">";
    wf.use_cases.forEach(function (ucId) {
      html += "<li>" + link("#/usecase/" + ucId, ucId) + "</li>";
    });
    html += "</ul><h2>Trace records</h2><p>" + esc(wf.traces.join(", ") || "No trace identifier") + "</p>";
    if (wf.unresolved) html += '<p><span class="pill warn">Unresolved</span> ' + esc(wf.unresolved) + "</p>";
    html += "<h2>Editable Mermaid source</h2><pre class=\"source\">" + esc(wf.flowchart_source) + "</pre>";
    return html;
  }

  function bindWorkflowTabs(id) {
    const wf = byId(data.workflows, "workflow_id", id);
    document.querySelectorAll(".tabs button").forEach(function (button) {
      button.addEventListener("click", function () {
        document.querySelectorAll(".tabs button").forEach(function (other) { other.setAttribute("aria-selected", "false"); });
        button.setAttribute("aria-selected", "true");
        const kind = button.getAttribute("data-kind");
        const host = document.getElementById("wf-diagram");
        host.innerHTML = diagramBlock(wf.workflow_id + "-" + kind, wf.workflow_id + " " + kind);
        bindDiagrams(host);
      });
    });
  }

  function requirementPage(id) {
    const req = byId(data.requirements, "requirement_id", id);
    if (!req) return missing(id);
    let html = "<h1>" + esc(req.requirement_id) + "</h1><p>" + esc(req.requirement_statement) + "</p>";
    html += "<p>Feature " + esc(req.feature_id) + " · Module " + link("#/module/" + req.module_id, req.module_id) + "</p>";
    html += '<p><span class="pill">' + esc(req.verification_status) + "</span></p><h2>Workflows</h2><ul class=\"clean\">";
    data.workflows.filter(function (wf) { return wf.requirements.indexOf(id) !== -1 || wf.trace_requirements.indexOf(id) !== -1; }).forEach(function (wf) {
      html += "<li>" + link("#/workflow/" + wf.workflow_id, wf.workflow_id + " " + wf.workflow_name) + "</li>";
    });
    html += "</ul>";
    return html;
  }

  function useCasePage(id) {
    const uc = byId(data.use_cases, "use_case_id", id);
    if (!uc) return missing(id);
    let html = "<h1>" + esc(uc.use_case_id + " " + uc.use_case_name) + "</h1>";
    html += "<p>Module " + link("#/module/" + uc.module_id, uc.module_id) + "</p>";
    html += "<p>" + esc(uc.summary) + "</p><h2>Related workflows</h2><ul class=\"clean\">";
    (uc.workflows || []).forEach(function (wfId) {
      html += "<li>" + link("#/workflow/" + wfId, wfId) + "</li>";
    });
    html += "</ul>";
    return html;
  }

  function modelPage() {
    let html = "<h1>Multi-business operating model</h1>";
    html += '<p class="lede">One tenant may operate several businesses. Each business may run several workflow definitions and instances. This is not one workflow per tenant.</p>';
    html += diagramBlock("MODEL-TENANT", "One tenant, several businesses");
    html += diagramBlock("MODEL-SCOPE", "Entitlement, activation, and isolation");
    html += "<h2>Confirmed requirements</h2><ul class=\"clean\">";
    data.confirmed_model.forEach(function (item) { html += "<li>" + esc(item) + "</li>"; });
    html += "</ul><h2>Proposed MBD decisions</h2><table><thead><tr><th>ID</th><th>Open question</th></tr></thead><tbody>";
    data.mbd.forEach(function (item) {
      html += "<tr><td>" + esc(item.id) + '</td><td><span class="pill warn">Proposed</span> ' + esc(item.question) + "</td></tr>";
    });
    html += "</tbody></table>";
    return html;
  }

  function enginePage() {
    let html = "<h1>Shared workflow engine</h1>";
    html += '<p class="lede">Definition lifecycle and instance lifecycle are separate. Several definitions may run at the same time in one business and one tenant. Basic Task Management remains usable when Configurable Workflow Management is not activated.</p>';
    html += diagramBlock("ENGINE-DEFINITION", "Definition lifecycle");
    html += diagramBlock("ENGINE-INSTANCE", "Instance lifecycle");
    html += diagramBlock("ENGINE-CONCURRENT", "Concurrent definitions in one business");
    return html;
  }

  function scenarioIndex() {
    let html = "<h1>Priority end-to-end scenarios</h1><div class=\"grid\">";
    data.scenarios.forEach(function (scenario) {
      html += card("#/scenario/" + scenario.id, scenario.id + ". " + scenario.title, scenario.summary);
    });
    html += "</div>";
    return html;
  }

  function scenarioPage(id) {
    const scenario = data.scenarios.find(function (item) { return item.id === id; });
    if (!scenario) return missing(id);
    let html = "<h1>Scenario " + esc(scenario.id + ". " + scenario.title) + "</h1><p>" + esc(scenario.summary) + "</p>";
    html += diagramBlock("SCENARIO-" + scenario.id, scenario.title);
    html += "<h2>Required steps</h2><ul class=\"clean\">" + scenario.required.map(function (step) { return "<li>" + esc(step) + "</li>"; }).join("") + "</ul>";
    html += "<h2>Optional integrations</h2><ul class=\"clean\">" + scenario.optional.map(function (step) { return "<li>" + esc(step) + "</li>"; }).join("") + "</ul>";
    html += "<h2>Unresolved policy assumptions</h2><ul class=\"clean\">" + scenario.unresolved.map(function (step) { return "<li>" + esc(step) + "</li>"; }).join("") + "</ul>";
    return html;
  }

  function dependencyPage() {
    let html = "<h1>Module dependencies</h1><p class=\"lede\">Required dependencies block or fall back as recorded. Optional dependencies do not make the dependent module inoperable. DEP-0009 keeps Task Management on its default path when Configurable Workflow Management is absent.</p>";
    html += diagramBlock("DEP-MAP", "Required and optional dependencies");
    html += "<table><thead><tr><th>ID</th><th>Module</th><th>Depends on</th><th>Type</th><th>Fallback</th></tr></thead><tbody>";
    data.dependencies.forEach(function (dep) {
      html += "<tr><td>" + esc(dep.dependency_id) + "</td><td>" + link("#/module/" + dep.module_id, dep.module_id) + "</td><td>" + link("#/module/" + dep.depends_on_id, dep.depends_on_id) + "</td><td>" + esc(dep.dependency_type) + "</td><td>" + esc(dep.fallback_if_absent) + "</td></tr>";
    });
    html += "</tbody></table>";
    return html;
  }

  function searchPage(query) {
    const q = query.trim().toLowerCase();
    const hits = [];
    function consider(kind, id, name, hash) {
      if (!q) return;
      if ((id + " " + name).toLowerCase().indexOf(q) !== -1) hits.push({ kind: kind, id: id, name: name, hash: hash });
    }
    data.domains.forEach(function (item) { consider("Domain", item.domain_id, item.domain_name, "#/domain/" + item.domain_id); });
    data.modules.forEach(function (item) { consider("Module", item.module_id, item.module_name, "#/module/" + item.module_id); });
    data.submodules.forEach(function (item) { consider("Submodule", item.submodule_id, item.submodule_name, "#/submodule/" + item.submodule_id); });
    data.features.forEach(function (item) { consider("Feature", item.feature_id, item.feature_name, "#/submodule/" + item.submodule_id); });
    data.workflows.forEach(function (item) { consider("Workflow", item.workflow_id, item.workflow_name, "#/workflow/" + item.workflow_id); });
    data.requirements.forEach(function (item) { consider("Requirement", item.requirement_id, item.requirement_statement, "#/requirement/" + item.requirement_id); });
    data.use_cases.forEach(function (item) { consider("Use case", item.use_case_id, item.use_case_name, "#/usecase/" + item.use_case_id); });
    let html = "<h1>Search</h1><p class=\"meta\">" + hits.length + " results for " + esc(query) + "</p><ul class=\"clean\">";
    hits.slice(0, 200).forEach(function (hit) {
      html += "<li><span class=\"pill\">" + esc(hit.kind) + "</span> " + link(hit.hash, hit.id + " " + hit.name) + "</li>";
    });
    html += "</ul>";
    return html;
  }

  function missing(id) {
    return "<h1>Not found</h1><p>No record matches " + esc(id) + ".</p>";
  }

  function route() {
    const hash = location.hash || "#/";
    const parts = hash.replace(/^#\//, "").split("/");
    let html = "";
    if (hash === "#/" || hash === "#") html = masterFlow();
    else if (parts[0] === "overview") html = home();
    else if (parts[0] === "stage") html = stagePage(parts[1]);
    else if (parts[0] === "ecosystem") html = ecosystem();
    else if (parts[0] === "domain") html = domainPage(parts[1]);
    else if (parts[0] === "module") html = modulePage(parts[1]);
    else if (parts[0] === "submodule") html = submodulePage(parts[1]);
    else if (parts[0] === "workflows") html = workflowList();
    else if (parts[0] === "workflow") html = workflowPage(parts[1]);
    else if (parts[0] === "requirement") html = requirementPage(parts[1]);
    else if (parts[0] === "usecase") html = useCasePage(parts[1]);
    else if (parts[0] === "model") html = modelPage();
    else if (parts[0] === "engine") html = enginePage();
    else if (parts[0] === "scenarios") html = scenarioIndex();
    else if (parts[0] === "scenario") html = scenarioPage(parts[1]);
    else if (parts[0] === "dependencies") html = dependencyPage();
    else if (parts[0] === "search") html = searchPage(decodeURIComponent(parts.slice(1).join("/") || ""));
    else html = missing(hash);
    view.innerHTML = html;
    bindDiagrams(view);
    if (parts[0] === "workflows") {
      ["type-filter", "industry-filter", "standalone-filter"].forEach(function (id) {
        document.getElementById(id).addEventListener("change", paintWorkflows);
      });
      paintWorkflows();
    }
    if (parts[0] === "workflow") bindWorkflowTabs(parts[1]);
    window.scrollTo(0, 0);
  }

  function runSearch() {
    location.hash = "#/search/" + encodeURIComponent(search.value.trim());
  }

  document.getElementById("search-go").addEventListener("click", runSearch);
  search.addEventListener("keydown", function (event) {
    if (event.key === "Enter") runSearch();
  });
  window.addEventListener("hashchange", route);
  renderTree();
  route();
})();
