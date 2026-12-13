---
type: "Dataset"
title: "OAC_RISK_Amenazas sequia"
description: "Capa vectorial c_bo_oac:1_Amenazas sequia de Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_oieau_c_bo_oac_1_amenazas_sequia"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_oieau_c_bo_oac_1_amenazas_sequia)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_oac_1_amenazas_sequia/metadata.json"
    title: "Metadatos de c_bo_oac:1_Amenazas sequia en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_oac_1_amenazas_sequia/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "OAC_RISK_Amenazas sequia"
    alt_label:
      - "c_bo_oac:1_Amenazas sequia"
      - "geodatosbolivia_mmaya_oieau_c_bo_oac_1_amenazas_sequia"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_bo_oac_1_amenazas_sequia/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 530110
      sha256: "762e198037b6af869753bbdc42159ae170c3fb56f517070e450e30a17e2b8f6a"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_bo_oac_1_amenazas_sequia/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1233484
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_bo_oac_1_amenazas_sequia/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 198903
      sha256: "1f6e7e4188b47bd0d42716396f65d0c058ae563dcbda510668d50fde23deae81"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_oac_1_amenazas_sequia/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_oac_1_amenazas_sequia/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_oac_1_amenazas_sequia/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-67.005947, -18.681702, -64.188284, -15.72678]
---

# OAC_RISK_Amenazas sequia

Capa vectorial c_bo_oac:1_Amenazas sequia de Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `c_bo_oac:1_Amenazas sequia`[^metadata]
- **Fuente:** [Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)](../services/mmaya_oieau.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_oieau_c_bo_oac_1_amenazas_sequia`](https://archive.org/details/geodatosbolivia_mmaya_oieau_c_bo_oac_1_amenazas_sequia)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 4
- **Extensión WGS84:** `[-67.005947, -18.681702, -64.188284, -15.72678]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_oac_1_amenazas_sequia/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_oieau_c_bo_oac_1_amenazas_sequia) (`https://archive.org/details/geodatosbolivia_mmaya_oieau_c_bo_oac_1_amenazas_sequia`).
[^metadata]: Metadatos de c_bo_oac:1_Amenazas sequia en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_oac_1_amenazas_sequia/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_oac_1_amenazas_sequia/datapackage.json`).
