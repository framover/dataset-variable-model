classdef SpecificationTest < matlab.unittest.TestCase
%SpecificationTest The MATLAB validator of the Dataset Structure Model reads the schemas and agrees with the cases
%
%   Needs its src/matlab and the matlab folder of this repository on the path.

    properties (TestParameter)
        Case = readCases()
    end

    methods (Test)
        function document(testCase, Case)
            errors = validate(Case.document, Case.schema);
            testCase.verifyEqual(isempty(errors), Case.valid, strjoin(errors, newline))
        end

        function vocabulariesAreValid(testCase)
            testCase.verifyEmpty(validate(readJson("vocabularies", "core.json"), "types"))
            testCase.verifyEmpty(validate(readJson("conformance", "types.json").vocabulary, "types"))
        end
    end
end

function errors = validate(document, name)
    errors = dsm.internal.schemaValidationErrors(document, readJson("schema", name + ".schema.json"));
end

function document = readJson(varargin)
    document = jsondecode(fileread(fullfile(dvm.folder(), varargin{:})));
end

function parameters = readCases()
    cases = readJson("conformance", "documents.json").cases;
    if ~iscell(cases)
        cases = num2cell(cases);
    end
    names = cellfun(@(item) string(item.name), cases);
    parameters = cell2struct(cases(:), matlab.lang.makeValidName(names(:)));
end
