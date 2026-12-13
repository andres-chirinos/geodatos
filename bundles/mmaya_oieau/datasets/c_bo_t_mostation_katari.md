---
type: "Dataset"
title: "BO_MO_Katari monitoring stations"
description: "Capa vectorial c_bo:t_mostation_Katari de Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_oieau_c_bo_t_mostation_katari"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_oieau_c_bo_t_mostation_katari)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_t_mostation_katari/metadata.json"
    title: "Metadatos de c_bo:t_mostation_Katari en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_t_mostation_katari/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "BO_MO_Katari monitoring stations"
    alt_label:
      - "c_bo:t_mostation_Katari"
      - "geodatosbolivia_mmaya_oieau_c_bo_t_mostation_katari"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_bo_t_mostation_katari/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 53151
      sha256: "8bc86a698c6a392a46b059f60c96a2d936a66021235782426b6c8bf9481b2a26"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_bo_t_mostation_katari/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 545964
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_bo_t_mostation_katari/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 46373
      sha256: "185acec4633fa62d5ce50e4db73ceaad597dac553a85197b1a7f847ed518f0ab"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_t_mostation_katari/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_t_mostation_katari/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_t_mostation_katari/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.143962, -16.967001, -68.078299, -16.035558]
---

# BO_MO_Katari monitoring stations

Capa vectorial c_bo:t_mostation_Katari de Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `c_bo:t_mostation_Katari`[^metadata]
- **Fuente:** [Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)](../services/mmaya_oieau.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_oieau_c_bo_t_mostation_katari`](https://archive.org/details/geodatosbolivia_mmaya_oieau_c_bo_t_mostation_katari)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 599
- **Extensión WGS84:** `[-69.143962, -16.967001, -68.078299, -16.035558]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_t_mostation_katari/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_oieau_c_bo_t_mostation_katari) (`https://archive.org/details/geodatosbolivia_mmaya_oieau_c_bo_t_mostation_katari`).
[^metadata]: Metadatos de c_bo:t_mostation_Katari en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_t_mostation_katari/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_t_mostation_katari/datapackage.json`).
