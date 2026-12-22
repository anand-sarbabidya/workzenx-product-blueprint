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

  let audience = localStorage.getItem("wz-audience") || "management";

  function setAudience(next) {
    audience = next;
    localStorage.setItem("wz-audience", next);
    document.body.dataset.audience = next;
    document.querySelectorAll("[data-audience]").forEach(function (button) {
      button.setAttribute("aria-pressed", button.getAttribute("data-audience") === next ? "true" : "false");
    });
    renderTree();
  }

  function closeNav() {
    document.body.classList.remove("nav-open");
    const toggle = document.getElementById("menu-toggle");
    const backdrop = document.getElementById("nav-backdrop");
    if (toggle) toggle.setAttribute("aria-expanded", "false");
    if (backdrop) backdrop.hidden = true;
  }

  function renderTree() {
    const parts = ['<button class="navitem nav-close" type="button" data-close-nav="1">Close menu</button>'];
    if (audience === "management") {
      parts.push('<button class="navitem" data-hash="#/">Executive overview</button>');
      parts.push('<button class="navitem" data-hash="#/model">Operating model</button>');
      parts.push('<button class="navitem" data-hash="#/flow">Master end-to-end business flow</button>');
      parts.push('<button class="navitem" data-hash="#/scenario/G">Hotel example</button>');
      parts.push('<button class="navitem" data-hash="#/scenario/K">Software company example</button>');
      parts.push('<button class="navitem" data-hash="#/scenario/D">Attendance example</button>');
      parts.push('<button class="navitem" data-hash="#/analysis">Open detailed documentation</button>');
      parts.push('<button class="navitem" data-hash="#/research">Competitor research</button>');
    } else if (audience === "developer") {
      parts.push('<button class="navitem" data-hash="#/develop">Modules</button>');
      parts.push('<button class="navitem" data-hash="#/dependencies">Dependencies</button>');
      parts.push('<button class="navitem" data-hash="#/decisions">Unresolved decisions</button>');
      parts.push('<button class="navitem" data-hash="#/research">Competitor research</button>');
      data.modules.forEach(function (mod) {
        parts.push('<button class="navitem" data-hash="#/module/' + mod.module_id + '">' + esc(mod.module_name) + "</button>");
      });
    } else {
      parts.push('<button class="navitem" data-hash="#/analysis">Documentation home</button>');
      parts.push('<button class="navitem" data-hash="#/ecosystem">Domains and modules</button>');
      parts.push('<button class="navitem" data-hash="#/features">Features</button>');
      parts.push('<button class="navitem" data-hash="#/requirements">Functional requirements</button>');
      parts.push('<button class="navitem" data-hash="#/rules">Business rules</button>');
      parts.push('<button class="navitem" data-hash="#/workflows">Workflows</button>');
      parts.push('<button class="navitem" data-hash="#/usecases">Use cases</button>');
      parts.push('<button class="navitem" data-hash="#/acceptance">Acceptance criteria</button>');
      parts.push('<button class="navitem" data-hash="#/trace">Requirements traceability</button>');
      parts.push('<button class="navitem" data-hash="#/research">Competitor research</button>');
      parts.push('<button class="navitem" data-hash="#/coverage">Reference coverage</button>');
      parts.push('<button class="navitem" data-hash="#/decisions">Outstanding decisions</button>');
      data.domains.forEach(function (domain) {
        parts.push("<details><summary>" + esc(domain.domain_name) + "</summary>");
        parts.push('<button class="navitem" data-hash="#/domain/' + domain.domain_id + '">Open domain</button>');
        data.modules.filter(function (mod) { return mod.domain_id === domain.domain_id; }).forEach(function (mod) {
          parts.push("<details><summary>" + esc(mod.module_name) + "</summary>");
          parts.push('<button class="navitem" data-hash="#/module/' + mod.module_id + '">Open module</button>');
          data.submodules.filter(function (sub) { return sub.module_id === mod.module_id; }).forEach(function (sub) {
            parts.push('<button class="navitem" data-hash="#/submodule/' + sub.submodule_id + '">' + esc(sub.submodule_name) + "</button>");
          });
          parts.push("</details>");
        });
        parts.push("</details>");
      });
    }
    tree.innerHTML = parts.join("");
    tree.querySelectorAll("[data-hash]").forEach(function (button) {
      button.addEventListener("click", function () {
        location.hash = button.getAttribute("data-hash");
        closeNav();
      });
    });
    const closer = tree.querySelector("[data-close-nav]");
    if (closer) closer.addEventListener("click", closeNav);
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
      '<p class="meta source-link">Editable source: ' + link("diagrams/sources/" + id + ".mmd", id + ".mmd") + "</p>" +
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
        if (!frame.requestFullscreen) return;
        const opened = frame.requestFullscreen();
        if (opened && typeof opened.catch === "function") opened.catch(function () {});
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

  function panel(id, title, body, selected) {
    return '<section class="tab-panel" data-panel="' + id + '"' + (selected ? "" : " hidden") + "><h2>" + esc(title) + "</h2>" + body + "</section>";
  }

  function modulePage(id) {
    const mod = byId(data.modules, "module_id", id);
    if (!mod) return missing(id);
    const subs = data.submodules.filter(function (sub) { return sub.module_id === id; });
    const feats = data.features.filter(function (feat) { return feat.canonical_owner === id || feat.submodule_id && subs.some(function (sub) { return sub.submodule_id === feat.submodule_id; }); });
    const wfs = data.workflows.filter(function (wf) { return wf.module_id === id; });
    const deps = data.dependencies.filter(function (dep) { return dep.module_id === id; });
    const reqs = data.requirements.filter(function (req) { return req.module_id === id; });
    const subIds = subs.map(function (sub) { return sub.submodule_id; });
    const rules = data.rules.filter(function (rule) { return rule.owner_id === id || subIds.indexOf(rule.owner_id) !== -1; });
    const cases = data.use_cases.filter(function (uc) { return uc.module_id === id; });
    const reqIds = reqs.map(function (req) { return req.requirement_id; });
    const criteria = data.acceptance_criteria.filter(function (item) { return reqIds.indexOf(item.parent_id) !== -1; });
    const assignments = data.role_assignments.filter(function (row) { return row.module_id === id; });
    const tabs = [
      ["purpose", "Purpose and scope"],
      ["structure", "Submodules and features"],
      ["dependencies", "Dependencies"],
      ["people", "Actors and permissions"],
      ["requirements", "Requirements"],
      ["rules", "Business rules"],
      ["states", "Statuses and transitions"],
      ["workflows", "Workflow diagrams"],
      ["usecases", "Use cases"],
      ["acceptance", "Acceptance criteria"],
      ["decisions", "Unresolved decisions"],
      ["readiness", "Development readiness"],
      ["research", "Research references"]
    ];
    let html = "<h1>" + esc(mod.module_name) + "</h1>";
    html += '<p class="meta">' + esc(mod.module_id) + "</p>";
    html += '<div class="tabs" role="tablist">';
    tabs.forEach(function (tab, index) {
      html += '<button type="button" role="tab" data-tab="' + tab[0] + '" aria-selected="' + (index === 0 ? "true" : "false") + '">' + esc(tab[1]) + "</button>";
    });
    html += "</div>";
    html += panel("purpose", "Purpose and functional scope", "<p>" + esc(mod.purpose) + "</p><p><strong>Functional scope.</strong> " + esc(mod.scope) + "</p><p><strong>Standalone operation.</strong> " + esc(mod.standalone) + "</p>" + diagramBlock(id, mod.module_name + " structure"), true);
    let structure = "<ul class=\"clean\">";
    subs.forEach(function (sub) {
      structure += "<li>" + link("#/submodule/" + sub.submodule_id, sub.submodule_id + " " + sub.submodule_name) + "</li>";
    });
    structure += "</ul><h3>Features</h3><ul class=\"clean\">";
    feats.forEach(function (feat) {
      structure += "<li>" + esc(feat.feature_id + " " + feat.feature_name) + "</li>";
    });
    structure += "</ul>";
    html += panel("structure", "Submodules and features", structure);
    let depHtml = deps.length ? "<table><thead><tr><th>Dependency</th><th>Depends on</th><th>Type</th><th>If absent</th></tr></thead><tbody>" : "<p>No module dependency is recorded for this module.</p>";
    deps.forEach(function (dep) {
      depHtml += "<tr><td>" + esc(dep.dependency_id) + "</td><td>" + link("#/module/" + dep.depends_on_id, dep.depends_on_id) + "</td><td>" + esc(dep.dependency_type) + "</td><td>" + esc(dep.fallback_if_absent) + "</td></tr>";
    });
    if (deps.length) depHtml += "</tbody></table>";
    html += panel("dependencies", "Required and optional dependencies", depHtml);
    let people = "<p>" + esc(mod.actors || "Actors are named on the related workflows.") + "</p>";
    if (!assignments.length) people += "<p>No role assignment is recorded for this module in the draft permission register.</p>";
    else {
      people += "<table><thead><tr><th>Role</th><th>Permission</th><th>Visibility</th><th>Approval authority</th></tr></thead><tbody>";
      assignments.forEach(function (row) {
        const role = byId(data.roles, "role_id", row.role_id) || {};
        const perm = byId(data.permissions, "permission_id", row.permission_id) || {};
        people += "<tr><td>" + esc((role.role_name || row.role_id)) + "</td><td>" + esc(perm.permission_name || row.permission_id) + "</td><td>" + esc(row.data_visibility) + "</td><td>" + esc(row.approval_authority) + "</td></tr>";
      });
      people += "</tbody></table>";
    }
    html += panel("people", "Actors and permissions", people);
    let reqHtml = "<ul class=\"clean\">";
    reqs.forEach(function (req) {
      reqHtml += "<li>" + link("#/requirement/" + req.requirement_id, req.requirement_id) + " " + esc(req.requirement_statement) + "</li>";
    });
    reqHtml += "</ul>";
    html += panel("requirements", "Functional requirements", reqs.length ? reqHtml : "<p>No functional requirement is recorded for this module.</p>");
    let ruleHtml = "<ul class=\"clean\">";
    rules.forEach(function (rule) {
      ruleHtml += "<li>" + esc(rule.rule_id + " (" + rule.rule_type + "): " + rule.rule_name) + "</li>";
    });
    ruleHtml += "</ul>";
    html += panel("rules", "Business rules", rules.length ? ruleHtml : "<p>No business rule is recorded for this module.</p>");
    let stateHtml = "";
    wfs.forEach(function (wf) {
      stateHtml += "<details><summary>" + esc(wf.workflow_name) + "</summary><p>" + esc(wf.state_transitions || "No entity transition is named in this workflow draft.") + "</p>" + diagramBlock(wf.workflow_id + "-state", wf.workflow_name + " state diagram") + "</details>";
    });
    html += panel("states", "Entity statuses and transitions", stateHtml || "<p>No workflow state record is available for this module.</p>");
    let wfHtml = "";
    wfs.forEach(function (wf) {
      wfHtml += "<details><summary>" + esc(wf.workflow_id + " " + wf.workflow_name) + "</summary><p>" + link("#/workflow/" + wf.workflow_id, "Open workflow") + "</p>" + diagramBlock(wf.workflow_id + "-flowchart", wf.workflow_name) + "</details>";
    });
    html += panel("workflows", "Workflow diagrams", wfHtml || "<p>No workflow is recorded for this module.</p>");
    let ucHtml = "<ul class=\"clean\">";
    cases.forEach(function (uc) {
      ucHtml += "<li>" + link("#/usecase/" + uc.use_case_id, uc.use_case_id + " " + uc.use_case_name) + "</li>";
    });
    ucHtml += "</ul>";
    html += panel("usecases", "Use cases", cases.length ? ucHtml : "<p>No use case is recorded for this module.</p>");
    let acHtml = "<ul class=\"clean\">";
    criteria.forEach(function (item) {
      acHtml += "<li><strong>" + esc(item.acceptance_criterion_id) + "</strong> " + esc(item.criterion_statement) + "</li>";
    });
    acHtml += "</ul>";
    html += panel("acceptance", "Acceptance criteria", criteria.length ? acHtml : "<p>No acceptance criterion is linked to this module's requirements.</p>");
    html += panel("decisions", "Unresolved functional decisions", "<p>" + esc(mod.unresolved || "MBD-001 through MBD-010 remain proposed.") + "</p>");
    html += panel("readiness", "Development readiness status", "<p>" + esc(mod.readiness) + "</p><p>This page presents the approved draft specification only. It does not add a database schema, API, architecture decision, or implementation design.</p>");
    let researchHtml = "";
    wfs.forEach(function (wf) {
      researchHtml += "<details class=\"research-refs\"><summary>" + esc(wf.workflow_id + " " + wf.workflow_name) + "</summary>";
      researchHtml += researchBody(wf, true);
      researchHtml += "</details>";
    });
    html += panel("research", "Research references", researchHtml || "<p>No workflow is recorded for this module.</p>");
    return html;
  }

  function bindModuleTabs() {
    const buttons = document.querySelectorAll("[data-tab]");
    if (!buttons.length) return;
    buttons.forEach(function (button) {
      button.addEventListener("click", function () {
        buttons.forEach(function (other) { other.setAttribute("aria-selected", "false"); });
        button.setAttribute("aria-selected", "true");
        const selected = button.getAttribute("data-tab");
        document.querySelectorAll("[data-panel]").forEach(function (panelNode) {
          panelNode.hidden = panelNode.getAttribute("data-panel") !== selected;
        });
        bindDiagrams(view);
      });
    });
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
    html += "<h3>Alternative path</h3><p>" + esc(wf.alternative_flow || "No alternative path is named in this draft.") + "</p>";
    html += "<h3>Exception path</h3><p>" + esc(wf.exception_flow || "No exception path is named in this draft.") + "</p>";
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
    html += researchSection(wf);
    html += "<h2>Editable Mermaid source</h2><pre class=\"source\">" + esc(wf.flowchart_source) + "</pre>";
    return html;
  }

  function docLink(url, label) {
    if (!url || url.indexOf("http") !== 0) return esc(label || "No documentation URL is recorded.");
    return '<a class="doc-link" href="' + esc(url) + '" target="_blank" rel="noopener noreferrer">' + esc(label || url) + "</a>";
  }

  function researchBody(wf, detailed) {
    const research = wf.research || { labels: [], references: [], supported_requirements: [], step_note: "" };
    let html = "<p>";
    (research.labels || []).forEach(function (label) {
      const warn = label === "Evidence pending" || label === "Partially supported functionality";
      html += '<span class="pill' + (warn ? " warn" : "") + '">' + esc(label) + "</span>";
    });
    html += "</p>";
    html += "<p>" + esc(research.step_note || "") + "</p>";
    html += "<h3>Workflow steps</h3>" + listOrNote(wf.operational_steps, "No operational step is named in this draft.");
    html += "<p class=\"meta\">No claim is assigned to an individual step. The traced requirements below are the items the evidence supports.</p>";
    html += "<h3>Requirements and features supported by the traces</h3><ul class=\"clean\">";
    (research.references || []).forEach(function (item) {
      if (!item.requirement_id && !item.feature_id) return;
      html += "<li>" + esc((item.requirement_id || "") + (item.feature_id ? " · " + item.feature_id + " " + item.feature_name : ""));
      if (detailed && item.requirement_statement) html += " — " + esc(item.requirement_statement);
      html += "</li>";
    });
    html += "</ul>";
    if (!(research.references || []).length) html += "<p>No trace is recorded for this workflow.</p>";
    (research.references || []).forEach(function (item) {
      html += '<article class="card research-card">';
      html += "<h3>" + esc(item.trace_id) + "</h3>";
      if (item.rationale_type === "stakeholder_requirement") {
        html += '<p><span class="pill">Stakeholder requirement</span></p>';
        html += "<p>No competitor company or product is named on this trace.</p>";
      } else {
        html += "<p><strong>Competitor.</strong> " + esc(item.company_name || "No company is named on the trace or its source record.") + "</p>";
        html += "<p><strong>Product.</strong> " + esc(item.product_name || "No product is named on the trace or its source record.");
        if (item.browse_key) html += " " + link("#/research/" + encodeURIComponent(item.browse_key), "Open this system");
        html += "</p>";
        if (item.browse_note) html += '<p class="meta">' + esc(item.browse_note) + "</p>";
        else if (item.identity_basis === "source record") {
          html += '<p class="meta">Company and product names come from the source record. The trace does not record those identifiers.</p>';
        }
        html += "<p><strong>Documented capability.</strong> " + esc(item.capability || "No discovered capability is named on this trace.") + "</p>";
        html += "<p><strong>Official documentation.</strong> " + docLink(item.source_url, item.source_title || item.source_url) + "</p>";
        html += "<p><strong>Document section.</strong> " + esc(item.document_section || "No document section is recorded.") + "</p>";
        html += "<p><strong>Evidence claim.</strong> " + esc(item.claim_id || "No evidence claim is recorded on this trace.") + "</p>";
        html += "<p><strong>Verification.</strong> Claim " + esc(item.claim_status || "not recorded") + ". Source " + esc(item.source_status || "not recorded") + ".</p>";
      }
      html += "<p><strong>How this influenced workzenX.</strong> " + esc(item.influence) + "</p>";
      if (detailed) {
        html += "<p class=\"meta\">Requirement " + esc(item.requirement_id || "none") + " · Feature " + esc(item.feature_id || "none");
        if (item.feature_status) html += " · Feature status " + esc(item.feature_status);
        if (item.requirement_status) html += " · Requirement status " + esc(item.requirement_status);
        if (item.source_id) html += " · Source " + esc(item.source_id);
        if (item.evidence_id) html += " · Evidence " + esc(item.evidence_id);
        if (item.source_type) html += " · " + esc(item.source_type);
        if (item.retrieval_status) html += " · Retrieval " + esc(item.retrieval_status);
        if (item.capability_id) html += " · Capability " + esc(item.capability_id);
        html += "</p>";
        if (item.claim_statement) html += "<p>" + esc(item.claim_statement) + "</p>";
      }
      html += "</article>";
    });
    return html;
  }

  function researchSection(wf) {
    if (audience === "management") {
      return '<details class="research-refs"><summary>Research references</summary>' + researchBody(wf, false) + "</details>";
    }
    return '<section class="research-refs"><h2>Research references</h2>' + researchBody(wf, true) + "</section>";
  }

  function scenarioReferences(scenario) {
    const ids = scenario.workflow_ids || [];
    let body = "<p>These workflows are the ones already associated with this scenario in the master flow.</p><ul class=\"clean\">";
    ids.forEach(function (workflowId) {
      const wf = byId(data.workflows, "workflow_id", workflowId);
      body += "<li>" + link("#/workflow/" + workflowId, workflowId + (wf ? " " + wf.workflow_name : ""));
      if (wf && wf.research) {
        body += " " + wf.research.labels.map(function (label) { return '<span class="pill">' + esc(label) + "</span>"; }).join("");
      }
      body += "</li>";
    });
    body += "</ul>";
    ids.forEach(function (workflowId) {
      const wf = byId(data.workflows, "workflow_id", workflowId);
      if (!wf) return;
      body += "<details><summary>" + esc(workflowId + " references") + "</summary>" + researchBody(wf, audience !== "management") + "</details>";
    });
    if (audience === "management") {
      return '<details class="research-refs"><summary>Research references</summary>' + body + "</details>";
    }
    return '<section class="research-refs"><h2>Research references</h2>' + body + "</section>";
  }

  function researchIndex() {
    let html = "<h1>Competitor research</h1>";
    html += '<p class="lede">Each system below is named on a workflow trace or on the source record for that trace. Open a system to see the workzenX modules, features, and workflows it influenced.</p>';
    html += '<div class="grid">';
    (data.competitors || []).forEach(function (entry) {
      html += '<article class="card"><h3>' + link("#/research/" + encodeURIComponent(entry.key), (entry.company_name || "Unnamed company") + " · " + (entry.product_name || "Unnamed product")) + "</h3>";
      html += '<p class="meta">' + entry.workflows.length + " workflows · " + entry.modules.length + " modules</p></article>";
    });
    html += "</div>";
    return html;
  }

  function researchProduct(rawKey) {
    const key = decodeURIComponent(rawKey || "");
    const entry = (data.competitors || []).find(function (item) { return item.key === key; });
    if (!entry) return missing(key);
    let html = "<p>" + link("#/research", "Competitor research") + "</p>";
    html += "<h1>" + esc((entry.company_name || "Unnamed company") + " · " + (entry.product_name || "Unnamed product")) + "</h1>";
    if (entry.product_id) html += '<p class="meta">' + esc(entry.product_id) + (entry.company_id ? " · " + esc(entry.company_id) : "") + "</p>";
    else html += '<p class="meta">This system is named on the source record. The workflow trace does not record a product identifier.</p>';
    if (entry.source_only_traces && entry.source_only_traces.length) {
      html += '<p class="meta">These traces name the system on the source record and do not record a product identifier: ' + esc(entry.source_only_traces.join(", ")) + ".</p>";
    }
    html += "<h2>Documented capabilities recorded on the traces</h2>";
    html += listOrNote(entry.capabilities, "No discovered capability text is recorded for this system.");
    html += "<h2>Official documentation</h2><ul class=\"clean\">";
    (entry.sources || []).forEach(function (url) { html += "<li>" + docLink(url, url) + "</li>"; });
    html += "</ul><h2>Modules influenced</h2><ul class=\"clean\">";
    entry.modules.forEach(function (moduleId) {
      const mod = byId(data.modules, "module_id", moduleId);
      html += "<li>" + link("#/module/" + moduleId, moduleId + (mod ? " " + mod.module_name : "")) + "</li>";
    });
    html += "</ul><h2>Features influenced</h2><ul class=\"clean\">";
    entry.features.forEach(function (featureId) {
      const feat = byId(data.features, "feature_id", featureId);
      html += "<li>" + esc(featureId + (feat ? " " + feat.feature_name : "")) + "</li>";
    });
    html += "</ul><h2>Workflows influenced</h2><ul class=\"clean\">";
    entry.workflows.forEach(function (workflowId) {
      const wf = byId(data.workflows, "workflow_id", workflowId);
      html += "<li>" + link("#/workflow/" + workflowId, workflowId + (wf ? " " + wf.workflow_name : "")) + "</li>";
    });
    html += "</ul>";
    return html;
  }

  function coveragePage() {
    const coverage = data.reference_coverage || { workflows: [], further_research_count: 0, workflow_count: 0 };
    let html = "<h1>Reference coverage</h1>";
    html += "<p>" + coverage.workflow_count + " workflows were checked against the existing trace, claim, and source registers. " + coverage.further_research_count + " workflows require further research.</p>";
    html += "<p>" + link("reports/REFERENCE_COVERAGE_REPORT.md", "Open the coverage report") + "</p>";
    html += "<ul class=\"clean\">";
    coverage.workflows.filter(function (row) { return row.further_research; }).forEach(function (row) {
      html += "<li>" + link("#/workflow/" + row.workflow_id, row.workflow_id + " " + row.workflow_name);
      html += '<details><summary>Why further research is required</summary><ul class="clean">';
      row.reasons.forEach(function (reason) { html += "<li>" + esc(reason) + "</li>"; });
      html += "</ul></details></li>";
    });
    html += "</ul>";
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
    html += "</ul><h2>Acceptance criteria</h2><ul class=\"clean\">";
    data.acceptance_criteria.filter(function (item) { return item.parent_id === id; }).forEach(function (item) {
      html += "<li><strong>" + esc(item.acceptance_criterion_id) + "</strong> " + esc(item.criterion_statement) + "</li>";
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
    html += scenarioReferences(scenario);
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
    (data.competitors || []).forEach(function (item) {
      consider("Competitor system", item.product_id || item.key, (item.company_name || "") + " " + (item.product_name || ""), "#/research/" + encodeURIComponent(item.key));
    });
    let html = "<h1>Search</h1><p class=\"meta\">" + hits.length + " results for " + esc(query) + "</p><ul class=\"clean\">";
    hits.slice(0, 200).forEach(function (hit) {
      html += "<li><span class=\"pill\">" + esc(hit.kind) + "</span> " + link(hit.hash, hit.id + " " + hit.name) + "</li>";
    });
    html += "</ul>";
    return html;
  }

  function managementHome() {
    const flow = data.master_flow;
    let html = "<h1>workzenX executive overview</h1>";
    html += '<p class="lede">A short reading path for management. The detailed blueprint stays available when a question needs it.</p>';
    html += "<h2>Product vision</h2><p>" + esc(data.vision.statement) + "</p><p>" + esc(data.vision.principle) + "</p><p>" + esc(data.vision.purchase) + "</p><p>" + esc(data.vision.boundary) + "</p>";
    html += "<h2>Operating model</h2><p>One customer organization can run several businesses. Each business keeps its own operations, roles, and workflows. A person may work in more than one business.</p>";
    html += "<p>" + link("#/model", "Open the operating model") + "</p>";
    html += "<h2>Master end-to-end business flow</h2><p>" + esc(flow.start) + "</p><p>" + esc(flow.end) + "</p>";
    html += "<ol class=\"clean\">" + flow.stages.map(function (stage) { return "<li>" + esc(stage.name) + "</li>"; }).join("") + "</ol>";
    html += "<p>" + link("#/flow", "Open the master flow and its stage links") + "</p>";
    html += "<h2>Standalone modules and the integrated suite</h2><div class=\"two\">";
    html += '<article class="card"><h3>Standalone module</h3><p>' + esc(flow.standalone.summary) + "</p></article>";
    html += '<article class="card"><h3>Integrated suite</h3><p>' + esc(flow.integrated.summary) + "</p></article></div>";
    html += "<h2>Three operating examples</h2><div class=\"grid\">";
    html += card("#/scenario/G", "Hotel stay", "A property reserves a room, checks the guest in, and checks the guest out.");
    html += card("#/scenario/K", "Software company", "A software business plans work, completes tasks, and records delivery.");
    html += card("#/scenario/D", "Attendance", "A business records working time without a hotel system, payroll, or task management.");
    html += "</div>";
    html += "<h2>Go deeper</h2><p>Open the detailed documentation for domains, requirements, workflows, acceptance criteria, and unresolved decisions.</p>";
    html += '<p><button type="button" class="text-button" data-open-analysis="1">Open detailed documentation</button></p>';
    return html;
  }

  function analysisHome() {
    const items = [
      ["#/ecosystem", "Domains, modules and submodules", "Start from a domain and open a module or submodule."],
      ["#/features", "Features and functional requirements", "See what each feature requires the system to do."],
      ["#/rules", "Business rules", "Confirmed constraints and configurable policies."],
      ["#/workflows", "Workflows", "Operational paths, including alternative and exception paths."],
      ["#/usecases", "Use cases", "Actor journeys linked to workflows."],
      ["#/acceptance", "Acceptance criteria", "Draft checks. These are not executed software tests."],
      ["#/trace", "Requirements traceability", "Links from a requirement to its workflow, use case, and acceptance criterion."],
      ["#/research", "Competitor research", "Existing systems and the workzenX workflows they influenced."],
      ["#/coverage", "Reference coverage", "Workflows whose recorded evidence still needs further research."],
      ["#/decisions", "Outstanding stakeholder decisions", "Proposed decisions that remain open."]
    ];
    let html = "<h1>Business analysis and QA</h1><p class=\"lede\">The same specification records, organized for review and test design.</p><div class=\"grid\">";
    items.forEach(function (item) { html += card(item[0], item[1], item[2]); });
    html += "</div>";
    return html;
  }

  function developerHome() {
    let html = "<h1>Developer view</h1><p class=\"lede\">Each module page uses the same sections. Open one section at a time. This view does not add schemas, APIs, or implementation design.</p><div class=\"grid\">";
    data.modules.forEach(function (mod) {
      html += card("#/module/" + mod.module_id, mod.module_name, mod.purpose);
    });
    html += "</div>";
    return html;
  }

  function featureList() {
    let html = "<h1>Features and functional requirements</h1><ul class=\"clean\">";
    data.features.forEach(function (feat) {
      const reqs = data.requirements.filter(function (req) { return req.feature_id === feat.feature_id; });
      html += "<li>" + esc(feat.feature_id + " " + feat.feature_name);
      reqs.forEach(function (req) { html += " — " + link("#/requirement/" + req.requirement_id, req.requirement_id); });
      html += "</li>";
    });
    html += "</ul>";
    return html;
  }

  function requirementList() {
    let html = "<h1>Functional requirements</h1><ul class=\"clean\">";
    data.requirements.forEach(function (req) {
      html += "<li>" + link("#/requirement/" + req.requirement_id, req.requirement_id) + " " + esc(req.requirement_statement) + "</li>";
    });
    return html + "</ul>";
  }

  function ruleList() {
    let html = "<h1>Business rules</h1><ul class=\"clean\">";
    data.rules.forEach(function (rule) {
      html += "<li>" + esc(rule.rule_id + " (" + rule.rule_type + "): " + rule.rule_name) + "</li>";
    });
    return html + "</ul>";
  }

  function useCaseList() {
    let html = "<h1>Use cases</h1><ul class=\"clean\">";
    data.use_cases.forEach(function (uc) {
      html += "<li>" + link("#/usecase/" + uc.use_case_id, uc.use_case_id + " " + uc.use_case_name) + "</li>";
    });
    return html + "</ul>";
  }

  function acceptanceList() {
    let html = "<h1>Acceptance criteria</h1><p class=\"lede\">Draft criteria for review. They are not executed software tests.</p><ul class=\"clean\">";
    data.acceptance_criteria.forEach(function (item) {
      const reqLink = item.parent_type === "requirement" ? link("#/requirement/" + item.parent_id, item.parent_id) : esc(item.parent_id);
      html += "<li><strong>" + esc(item.acceptance_criterion_id) + "</strong> " + reqLink + " " + esc(item.criterion_statement) + "</li>";
    });
    return html + "</ul>";
  }

  function traceList() {
    let html = "<h1>Requirements traceability</h1><table><thead><tr><th>Trace</th><th>Requirement</th><th>Workflow</th><th>Use case</th><th>Acceptance</th></tr></thead><tbody>";
    data.traces.forEach(function (row) {
      html += "<tr><td>" + esc(row.trace_id) + "</td><td>" + (row.requirement_id ? link("#/requirement/" + row.requirement_id, row.requirement_id) : "") + "</td><td>" + (row.workflow_id ? link("#/workflow/" + row.workflow_id, row.workflow_id) : "") + "</td><td>" + (row.use_case_id ? link("#/usecase/" + row.use_case_id, row.use_case_id) : "") + "</td><td>" + esc(row.acceptance_criterion_id || "") + "</td></tr>";
    });
    return html + "</tbody></table>";
  }

  function decisionList() {
    let html = "<h1>Outstanding stakeholder decisions</h1><p class=\"lede\">These decisions remain proposed. This presentation does not approve them.</p><ul class=\"clean\">";
    data.mbd.forEach(function (item) {
      html += "<li><strong>" + esc(item.id) + "</strong> " + esc(item.question) + "</li>";
    });
    return html + "</ul>";
  }

  function missing(id) {
    return "<h1>Not found</h1><p>No record matches " + esc(id) + ".</p>";
  }

  function route() {
    const hash = location.hash || "#/";
    const parts = hash.replace(/^#\//, "").split("/");
    let html = "";
    if (hash === "#/" || hash === "#") html = managementHome();
    else if (parts[0] === "flow") html = masterFlow();
    else if (parts[0] === "analysis") html = analysisHome();
    else if (parts[0] === "develop") html = developerHome();
    else if (parts[0] === "features") html = featureList();
    else if (parts[0] === "requirements") html = requirementList();
    else if (parts[0] === "rules") html = ruleList();
    else if (parts[0] === "usecases") html = useCaseList();
    else if (parts[0] === "acceptance") html = acceptanceList();
    else if (parts[0] === "trace") html = traceList();
    else if (parts[0] === "decisions") html = decisionList();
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
    else if (parts[0] === "research" && parts[1]) html = researchProduct(parts.slice(1).join("/"));
    else if (parts[0] === "research") html = researchIndex();
    else if (parts[0] === "coverage") html = coveragePage();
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
    if (parts[0] === "module") bindModuleTabs();
    const analysisButton = view.querySelector("[data-open-analysis]");
    if (analysisButton) {
      analysisButton.addEventListener("click", function () {
        setAudience("analyst");
        location.hash = "#/analysis";
      });
    }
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
  document.querySelectorAll("[data-audience]").forEach(function (button) {
    button.addEventListener("click", function () {
      const next = button.getAttribute("data-audience");
      setAudience(next);
      if (next === "management") location.hash = "#/";
      else if (next === "analyst") location.hash = "#/analysis";
      else location.hash = "#/develop";
      closeNav();
    });
  });
  document.getElementById("menu-toggle").addEventListener("click", function () {
    const open = !document.body.classList.contains("nav-open");
    document.body.classList.toggle("nav-open", open);
    this.setAttribute("aria-expanded", open ? "true" : "false");
    document.getElementById("nav-backdrop").hidden = !open;
  });
  document.getElementById("nav-backdrop").addEventListener("click", closeNav);
  document.addEventListener("keydown", function (event) {
    if (event.key === "Escape") closeNav();
  });
  setAudience(audience);
  route();
})();
