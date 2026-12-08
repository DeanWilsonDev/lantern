#include "lantern_nyx_imports.h"

#include "nyx/nyx-host-interop.hpp"

extern "C" void lantern_nyx_index_imports_once(nyx_runtime* runtime) {
    nyx::host::NyxRuntime* Runtime = nyx::capi::HostRuntime(runtime);
    if (Runtime == nullptr) return;
    Runtime->SetImportRevalidation(nyx::host::ImportRevalidation::OnRequest);
}
