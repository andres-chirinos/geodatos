---
type: "Dataset"
title: "CV_SW_principais_bacias"
description: "Capa vectorial c_cv:main_bassin de Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_oieau_c_cv_main_bassin"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_oieau_c_cv_main_bassin)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_cv_main_bassin/metadata.json"
    title: "Metadatos de c_cv:main_bassin en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_cv_main_bassin/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-15T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "CV_SW_principais_bacias"
    alt_label:
      - "c_cv:main_bassin"
      - "geodatosbolivia_mmaya_oieau_c_cv_main_bassin"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_cv_main_bassin/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3363894
      sha256: "e774d9ba4fe9e5fd358599df3de95c92fe40510f1b6616d30a9a8028c9019ae8"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_cv_main_bassin/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 7410623
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_cv_main_bassin/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 185483
      sha256: "ff8de0786f56828bf0347e1631b77612ad522abed33a3ab46dbec1bb36ae8767"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_cv_main_bassin/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_cv_main_bassin/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_cv_main_bassin/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-25.361188, 14.802617, -22.657562, 17.205161]
---

# CV_SW_principais_bacias

Capa vectorial c_cv:main_bassin de Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `c_cv:main_bassin`[^metadata]
- **Fuente:** [Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)](../services/mmaya_oieau.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_oieau_c_cv_main_bassin`](https://archive.org/details/geodatosbolivia_mmaya_oieau_c_cv_main_bassin)[^archive]
- **Fecha de archivado:** `2026-04-15`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 9
- **Extensión WGS84:** `[-25.361188, 14.802617, -22.657562, 17.205161]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_cv_main_bassin/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_oieau_c_cv_main_bassin) (`https://archive.org/details/geodatosbolivia_mmaya_oieau_c_cv_main_bassin`).
[^metadata]: Metadatos de c_cv:main_bassin en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_cv_main_bassin/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_cv_main_bassin/datapackage.json`).
