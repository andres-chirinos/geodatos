---
type: "Dataset"
title: "OAC_ENV_Rocha Geomorfologia"
description: "Capa vectorial c_bo_oac:Rocha_Geomorfologia de Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_oieau_c_bo_oac_rocha_geomorfologia"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_oieau_c_bo_oac_rocha_geomorfologia)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_oac_rocha_geomorfologia/metadata.json"
    title: "Metadatos de c_bo_oac:Rocha_Geomorfologia en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_oac_rocha_geomorfologia/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-15T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "OAC_ENV_Rocha Geomorfologia"
    alt_label:
      - "c_bo_oac:Rocha_Geomorfologia"
      - "geodatosbolivia_mmaya_oieau_c_bo_oac_rocha_geomorfologia"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_bo_oac_rocha_geomorfologia/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3025173
      sha256: "f6c455c29055898bb188dbc1f2bd7e74f790ec8da88e92494bc9e5cdb8db78a7"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_bo_oac_rocha_geomorfologia/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 11288760
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_bo_oac_rocha_geomorfologia/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 504720
      sha256: "ad53ff150e727bcc4c79927b003bca0adf2d370bec7bd0e44f81972163f08e94"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_oac_rocha_geomorfologia/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_oac_rocha_geomorfologia/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_oac_rocha_geomorfologia/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.535833, -17.87, -65.573333, -17.230833]
---

# OAC_ENV_Rocha Geomorfologia

Capa vectorial c_bo_oac:Rocha_Geomorfologia de Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `c_bo_oac:Rocha_Geomorfologia`[^metadata]
- **Fuente:** [Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)](../services/mmaya_oieau.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_oieau_c_bo_oac_rocha_geomorfologia`](https://archive.org/details/geodatosbolivia_mmaya_oieau_c_bo_oac_rocha_geomorfologia)[^archive]
- **Fecha de archivado:** `2026-04-15`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 18
- **Extensión WGS84:** `[-66.535833, -17.87, -65.573333, -17.230833]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_oac_rocha_geomorfologia/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_oieau_c_bo_oac_rocha_geomorfologia) (`https://archive.org/details/geodatosbolivia_mmaya_oieau_c_bo_oac_rocha_geomorfologia`).
[^metadata]: Metadatos de c_bo_oac:Rocha_Geomorfologia en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_oac_rocha_geomorfologia/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_oac_rocha_geomorfologia/datapackage.json`).
