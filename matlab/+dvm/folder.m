function path = folder()
%folder The folder of the specification, which holds schema, vocabularies and conformance
%
%   Example:
%       core = jsondecode(fileread(fullfile(dvm.folder(), "vocabularies", "core.json")));
    path = string(fileparts(fileparts(fileparts(mfilename("fullpath")))));
end
