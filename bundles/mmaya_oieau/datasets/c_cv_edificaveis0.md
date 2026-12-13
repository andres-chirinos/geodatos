---
type: "Dataset"
title: "CV_ENV_edificaveis0"
description: "Capa vectorial c_cv:edificaveis0 de Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_oieau_c_cv_edificaveis0"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_oieau_c_cv_edificaveis0)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_cv_edificaveis0/metadata.json"
    title: "Metadatos de c_cv:edificaveis0 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_cv_edificaveis0/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "CV_ENV_edificaveis0"
    alt_label:
      - "c_cv:edificaveis0"
      - "geodatosbolivia_mmaya_oieau_c_cv_edificaveis0"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_cv_edificaveis0/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 12723
      sha256: "b4768f18324986ee763bd42e4ddb8703111446e162c582dd45a9dce811c2cc05"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_cv_edificaveis0/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 24051
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_cv_edificaveis0/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 21471
      sha256: "821d033f6993de656c55cf0c81ba9038e75b12847a9f68c968e07ca7de283f14"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_cv_edificaveis0/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_cv_edificaveis0/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_cv_edificaveis0/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-24.87589, 16.853616, -24.870057, 16.860831]
---

# CV_ENV_edificaveis0

Capa vectorial c_cv:edificaveis0 de Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `c_cv:edificaveis0`[^metadata]
- **Fuente:** [Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)](../services/mmaya_oieau.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_oieau_c_cv_edificaveis0`](https://archive.org/details/geodatosbolivia_mmaya_oieau_c_cv_edificaveis0)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 7
- **Extensión WGS84:** `[-24.87589, 16.853616, -24.870057, 16.860831]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_cv_edificaveis0/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_oieau_c_cv_edificaveis0) (`https://archive.org/details/geodatosbolivia_mmaya_oieau_c_cv_edificaveis0`).
[^metadata]: Metadatos de c_cv:edificaveis0 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_cv_edificaveis0/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_cv_edificaveis0/datapackage.json`).
