---
type: "Dataset"
title: "BO_SW_Cuenca_Katari"
description: "Capa vectorial c_bo:Cuenca_Katari de Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau) archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "mmaya_oieau"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_mmaya_oieau_c_bo_cuenca_katari"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_oieau_c_bo_cuenca_katari)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_cuenca_katari/metadata.json"
    title: "Metadatos de c_bo:Cuenca_Katari en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_cuenca_katari/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "BO_SW_Cuenca_Katari"
    alt_label:
      - "c_bo:Cuenca_Katari"
      - "geodatosbolivia_mmaya_oieau_c_bo_cuenca_katari"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_bo_cuenca_katari/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 540458
      sha256: "3d55a950ab037e752e95cf3ccc7e291b295238b3b4f93c8d5e4dd3b83688c96f"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_bo_cuenca_katari/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1080552
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_bo_cuenca_katari/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 69851
      sha256: "cb929d44b28b936f37c6eb5e8a61101d8d96373d3f52f4939d1102c6d3761926"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/mmaya_oieau.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_cuenca_katari/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_cuenca_katari/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_cuenca_katari/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.231266, -17.062052, -68.063164, -15.954679]
---

# BO_SW_Cuenca_Katari

Capa vectorial c_bo:Cuenca_Katari de Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `c_bo:Cuenca_Katari`[^metadata]
- **Fuente:** [Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)](../services/mmaya_oieau.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_oieau_c_bo_cuenca_katari`](https://archive.org/details/geodatosbolivia_mmaya_oieau_c_bo_cuenca_katari)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-69.231266, -17.062052, -68.063164, -15.954679]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_cuenca_katari/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_oieau_c_bo_cuenca_katari) (`https://archive.org/details/geodatosbolivia_mmaya_oieau_c_bo_cuenca_katari`).
[^metadata]: Metadatos de c_bo:Cuenca_Katari en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_cuenca_katari/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_cuenca_katari/datapackage.json`).
