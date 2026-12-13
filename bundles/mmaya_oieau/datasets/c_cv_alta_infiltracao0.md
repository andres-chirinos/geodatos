---
type: "Dataset"
title: "CV_ENV_alta_infiltracao0"
description: "Capa vectorial c_cv:alta_infiltracao0 de Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_oieau_c_cv_alta_infiltracao0"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_oieau_c_cv_alta_infiltracao0)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_cv_alta_infiltracao0/metadata.json"
    title: "Metadatos de c_cv:alta_infiltracao0 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_cv_alta_infiltracao0/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "CV_ENV_alta_infiltracao0"
    alt_label:
      - "c_cv:alta_infiltracao0"
      - "geodatosbolivia_mmaya_oieau_c_cv_alta_infiltracao0"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_cv_alta_infiltracao0/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 5978
      sha256: "caf3b6b2ee7fd200ccd0fd719fa1ddcb404a15c6657b95fffd4aa8a5821980d6"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_cv_alta_infiltracao0/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 6313
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_cv_alta_infiltracao0/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 17354
      sha256: "303f886fecbfeaf5e3152f3c7d0b14b3d535d9241ece8b5484c9f351434a9533"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_cv_alta_infiltracao0/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_cv_alta_infiltracao0/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_cv_alta_infiltracao0/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-24.868546, 16.855282, -24.862149, 16.858493]
---

# CV_ENV_alta_infiltracao0

Capa vectorial c_cv:alta_infiltracao0 de Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `c_cv:alta_infiltracao0`[^metadata]
- **Fuente:** [Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)](../services/mmaya_oieau.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_oieau_c_cv_alta_infiltracao0`](https://archive.org/details/geodatosbolivia_mmaya_oieau_c_cv_alta_infiltracao0)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 2
- **Extensión WGS84:** `[-24.868546, 16.855282, -24.862149, 16.858493]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_cv_alta_infiltracao0/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_oieau_c_cv_alta_infiltracao0) (`https://archive.org/details/geodatosbolivia_mmaya_oieau_c_cv_alta_infiltracao0`).
[^metadata]: Metadatos de c_cv:alta_infiltracao0 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_cv_alta_infiltracao0/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_cv_alta_infiltracao0/datapackage.json`).
