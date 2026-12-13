---
type: "Dataset"
title: "CV_AD_ilhas_points"
description: "Capa vectorial c_cv:ilhas_points de Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_oieau_c_cv_ilhas_points"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_oieau_c_cv_ilhas_points)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_cv_ilhas_points/metadata.json"
    title: "Metadatos de c_cv:ilhas_points en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_cv_ilhas_points/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "CV_AD_ilhas_points"
    alt_label:
      - "c_cv:ilhas_points"
      - "geodatosbolivia_mmaya_oieau_c_cv_ilhas_points"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_cv_ilhas_points/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2051
      sha256: "b10065111533ee03bc9e3730c1ea090ee24456b899452469a22b6981a6da2618"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_cv_ilhas_points/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1869
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_cv_ilhas_points/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 17756
      sha256: "5ffe14cd2519aad18b5100f6eec227ca59ab0d2156fa28de3ad6c76d5fde37a5"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_cv_ilhas_points/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_cv_ilhas_points/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_cv_ilhas_points/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-25.13094, 14.92382, -22.802298, 17.236845]
---

# CV_AD_ilhas_points

Capa vectorial c_cv:ilhas_points de Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `c_cv:ilhas_points`[^metadata]
- **Fuente:** [Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)](../services/mmaya_oieau.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_oieau_c_cv_ilhas_points`](https://archive.org/details/geodatosbolivia_mmaya_oieau_c_cv_ilhas_points)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 10
- **Extensión WGS84:** `[-25.13094, 14.92382, -22.802298, 17.236845]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_cv_ilhas_points/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_oieau_c_cv_ilhas_points) (`https://archive.org/details/geodatosbolivia_mmaya_oieau_c_cv_ilhas_points`).
[^metadata]: Metadatos de c_cv:ilhas_points en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_cv_ilhas_points/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_cv_ilhas_points/datapackage.json`).
