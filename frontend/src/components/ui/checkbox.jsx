export function Checkbox({ checked, onCheckedChange, className = "" }) {
  return (
    <input
      type="checkbox"
      checked={checked}
      onChange={(e) => onCheckedChange(e.target.checked)}
      className={`w-4 h-4 text-blue-600 border-gray-300 rounded ${className}`}
    />
  );
}
