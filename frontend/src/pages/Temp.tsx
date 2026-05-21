import { useEffect, useState } from "react";

export default function Temp() {
  const [data, setData] = useState<{ message: string; status: string } | null>(null);

  useEffect(() => {
    fetch("/temptest")
      .then((res) => res.json())
      .then(setData)
      .catch(console.error);
  }, []);

  return (
    <div className="p-8">
      <h1 className="text-2xl font-bold mb-4">测试页</h1>
      <p className="text-muted-foreground">
        后端返回: {data ? JSON.stringify(data) : "加载中..."}
      </p>
    </div>
  );
}
