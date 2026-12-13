---
type: "Dataset"
title: "CV_ENV_redes_tecnicas0"
description: "Capa vectorial c_cv:redes_tecnicas0 de Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_oieau_c_cv_redes_tecnicas0"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_oieau_c_cv_redes_tecnicas0)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_cv_redes_tecnicas0/metadata.json"
    title: "Metadatos de c_cv:redes_tecnicas0 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_cv_redes_tecnicas0/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "CV_ENV_redes_tecnicas0"
    alt_label:
      - "c_cv:redes_tecnicas0"
      - "geodatosbolivia_mmaya_oieau_c_cv_redes_tecnicas0"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_cv_redes_tecnicas0/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2431
      sha256: "d70543c2666508d7cb048357b15f81dd5e4752104201b1b4c9022adc5695be4d"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_cv_redes_tecnicas0/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 543
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_cv_redes_tecnicas0/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 16685
      sha256: "beeac69e1b57c610265e61f640e1a762ca1745c4d276767b14aebeb5ea2fd8ee"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_cv_redes_tecnicas0/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_cv_redes_tecnicas0/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_cv_redes_tecnicas0/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-24.86417, 16.856905, -24.86417, 16.856905]
---

# CV_ENV_redes_tecnicas0

Capa vectorial c_cv:redes_tecnicas0 de Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `c_cv:redes_tecnicas0`[^metadata]
- **Fuente:** [Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)](../services/mmaya_oieau.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_oieau_c_cv_redes_tecnicas0`](https://archive.org/details/geodatosbolivia_mmaya_oieau_c_cv_redes_tecnicas0)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-24.86417, 16.856905, -24.86417, 16.856905]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_cv_redes_tecnicas0/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_oieau_c_cv_redes_tecnicas0) (`https://archive.org/details/geodatosbolivia_mmaya_oieau_c_cv_redes_tecnicas0`).
[^metadata]: Metadatos de c_cv:redes_tecnicas0 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_cv_redes_tecnicas0/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_cv_redes_tecnicas0/datapackage.json`).
