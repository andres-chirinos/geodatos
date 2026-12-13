---
type: "Dataset"
title: "CV_AD_cidade_polygon"
description: "Capa vectorial c_cv:cidade_polygon de Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_oieau_c_cv_cidade_polygon"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_oieau_c_cv_cidade_polygon)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_cv_cidade_polygon/metadata.json"
    title: "Metadatos de c_cv:cidade_polygon en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_cv_cidade_polygon/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-15T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "CV_AD_cidade_polygon"
    alt_label:
      - "c_cv:cidade_polygon"
      - "geodatosbolivia_mmaya_oieau_c_cv_cidade_polygon"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_cv_cidade_polygon/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1010291
      sha256: "4512f33e8b76b35d260d2d9eb6ab228530cd0e083a3275ca92ab8c814eebd665"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_cv_cidade_polygon/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1992765
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_cv_cidade_polygon/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 49318
      sha256: "8ecf9f3b48733d52f95c9323b09f716c40fd2053dec20c19cb2a724a199e540e"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_cv_cidade_polygon/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_cv_cidade_polygon/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_cv_cidade_polygon/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-25.131943, 14.864901, -22.838131, 17.205161]
---

# CV_AD_cidade_polygon

Capa vectorial c_cv:cidade_polygon de Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `c_cv:cidade_polygon`[^metadata]
- **Fuente:** [Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)](../services/mmaya_oieau.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_oieau_c_cv_cidade_polygon`](https://archive.org/details/geodatosbolivia_mmaya_oieau_c_cv_cidade_polygon)[^archive]
- **Fecha de archivado:** `2026-04-15`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 24
- **Extensión WGS84:** `[-25.131943, 14.864901, -22.838131, 17.205161]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_cv_cidade_polygon/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_oieau_c_cv_cidade_polygon) (`https://archive.org/details/geodatosbolivia_mmaya_oieau_c_cv_cidade_polygon`).
[^metadata]: Metadatos de c_cv:cidade_polygon en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_cv_cidade_polygon/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_cv_cidade_polygon/datapackage.json`).
