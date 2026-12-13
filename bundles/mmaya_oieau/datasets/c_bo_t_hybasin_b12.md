---
type: "Dataset"
title: "BO_SW_GHO Cuenca Rocha"
description: "Capa vectorial c_bo:t_hybasin_B12 de Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_oieau_c_bo_t_hybasin_b12"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_oieau_c_bo_t_hybasin_b12)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_t_hybasin_b12/metadata.json"
    title: "Metadatos de c_bo:t_hybasin_B12 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_t_hybasin_b12/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "BO_SW_GHO Cuenca Rocha"
    alt_label:
      - "c_bo:t_hybasin_B12"
      - "geodatosbolivia_mmaya_oieau_c_bo_t_hybasin_b12"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_bo_t_hybasin_b12/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 478755
      sha256: "a4a1c5baf8bce4d43aa29c46ab9abddb5c9c2c8b4636fa8ba1075d304ff71fc0"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_bo_t_hybasin_b12/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1237843
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_bo_t_hybasin_b12/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 119324
      sha256: "9e586631e4a7d15e04a3c7a8e607984e6bf12d088e08f87079b6edbb2b01eb4f"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_t_hybasin_b12/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_t_hybasin_b12/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_t_hybasin_b12/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.536191, -17.869627, -65.574698, -17.231371]
---

# BO_SW_GHO Cuenca Rocha

Capa vectorial c_bo:t_hybasin_B12 de Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `c_bo:t_hybasin_B12`[^metadata]
- **Fuente:** [Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)](../services/mmaya_oieau.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_oieau_c_bo_t_hybasin_b12`](https://archive.org/details/geodatosbolivia_mmaya_oieau_c_bo_t_hybasin_b12)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 25
- **Extensión WGS84:** `[-66.536191, -17.869627, -65.574698, -17.231371]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_t_hybasin_b12/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_oieau_c_bo_t_hybasin_b12) (`https://archive.org/details/geodatosbolivia_mmaya_oieau_c_bo_t_hybasin_b12`).
[^metadata]: Metadatos de c_bo:t_hybasin_B12 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_t_hybasin_b12/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_bo_t_hybasin_b12/datapackage.json`).
