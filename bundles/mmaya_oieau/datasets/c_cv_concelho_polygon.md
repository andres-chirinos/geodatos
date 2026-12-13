---
type: "Dataset"
title: "CV_AD_concelho_polygon"
description: "Capa vectorial c_cv:concelho_polygon de Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_oieau_c_cv_concelho_polygon"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_oieau_c_cv_concelho_polygon)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_cv_concelho_polygon/metadata.json"
    title: "Metadatos de c_cv:concelho_polygon en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_cv_concelho_polygon/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-15T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "CV_AD_concelho_polygon"
    alt_label:
      - "c_cv:concelho_polygon"
      - "geodatosbolivia_mmaya_oieau_c_cv_concelho_polygon"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_cv_concelho_polygon/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3638825
      sha256: "88593722d283565b1956ea532f860341c3f94070a8379c0da38b5e67d2744a4d"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_cv_concelho_polygon/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 8463064
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_cv_concelho_polygon/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 228590
      sha256: "5184f84b1c2262727e88d00314684c2bc5d4ceaf3425aa93c3fbc82f8545a59b"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_cv_concelho_polygon/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_cv_concelho_polygon/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_cv_concelho_polygon/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-25.361188, 14.802617, -22.657562, 17.205161]
---

# CV_AD_concelho_polygon

Capa vectorial c_cv:concelho_polygon de Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `c_cv:concelho_polygon`[^metadata]
- **Fuente:** [Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)](../services/mmaya_oieau.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_oieau_c_cv_concelho_polygon`](https://archive.org/details/geodatosbolivia_mmaya_oieau_c_cv_concelho_polygon)[^archive]
- **Fecha de archivado:** `2026-04-15`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 22
- **Extensión WGS84:** `[-25.361188, 14.802617, -22.657562, 17.205161]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_cv_concelho_polygon/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_oieau_c_cv_concelho_polygon) (`https://archive.org/details/geodatosbolivia_mmaya_oieau_c_cv_concelho_polygon`).
[^metadata]: Metadatos de c_cv:concelho_polygon en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_cv_concelho_polygon/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_cv_concelho_polygon/datapackage.json`).
