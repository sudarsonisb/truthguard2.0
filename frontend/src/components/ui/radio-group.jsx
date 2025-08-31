import { createContext, useContext } from "react";

const RadioGroupContext = createContext({ value: "", onValueChange: () => {} });

export function RadioGroup({ value, onValueChange, children }) {
  return (
    <RadioGroupContext.Provider value={{ value, onValueChange }}>
      <div>{children}</div>
    </RadioGroupContext.Provider>
  );
}

export function RadioGroupItem({ value, id }) {
  const { value: groupValue, onValueChange } = useContext(RadioGroupContext);
  return (
    <input
      type="radio"
      id={id}
      value={value}
      checked={groupValue === value}
      onChange={() => onValueChange(value)}
      className="w-4 h-4 text-blue-600 border-gray-300"
    />
  );
}
