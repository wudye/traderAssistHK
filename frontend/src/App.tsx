import {RouterProvider} from "react-router-dom";
import {Routers} from "@/routers/routers.tsx"


function App() {

  return (
    <>
      <RouterProvider router={Routers} />
    </>
  )
}

export default App
