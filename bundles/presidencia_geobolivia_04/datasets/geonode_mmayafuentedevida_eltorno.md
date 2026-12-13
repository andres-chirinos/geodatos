---
type: "Dataset"
title: "Área Natural de Manejo Integrado Fuente de Vida - GAM El Torno"
description: "Información geográfica del Área Natural de Manejo Integrado Fuente de Vida, creada mediante Ley Municipal Autonómica Nº 530 de fecha 30 de noviembre de 2023. Ubicada en la jurisdicción del municipio de El Torno del departamento de Santa Cruz."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "presidencia_geobolivia"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mmayafuentedevida_eltorno"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_mmayafuentedevida_eltorno)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmayafuentedevida_eltorno/metadata.json"
    title: "Metadatos de geonode:mmayafuentedevida_eltorno en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmayafuentedevida_eltorno/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Área Natural de Manejo Integrado Fuente de Vida - GAM El Torno"
    alt_label:
      - "geonode:mmayafuentedevida_eltorno"
      - "geodatosbolivia_presidencia_geobolivia_geonode_mmayafuentedevida_eltorno"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mmayafuentedevida_eltorno/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 7585
      sha256: "d5ca9b3575b6033d1fcead489735fb9ba13676e011629dcf6c1c9d9525561a70"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mmayafuentedevida_eltorno/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 14906
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mmayafuentedevida_eltorno/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 22609
      sha256: "fedbc2467052e98a2c7b7450690c1b5de6c43d6d01b8ffe4dc51df8e16916a85"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/presidencia_geobolivia.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmayafuentedevida_eltorno/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmayafuentedevida_eltorno/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmayafuentedevida_eltorno/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-63.529127, -18.085652, -63.404245, -17.923462]
---

# Área Natural de Manejo Integrado Fuente de Vida - GAM El Torno

Información geográfica del Área Natural de Manejo Integrado Fuente de Vida, creada mediante Ley Municipal Autonómica Nº 530 de fecha 30 de noviembre de 2023. Ubicada en la jurisdicción del municipio de El Torno del departamento de Santa Cruz.

## Ficha técnica

- **Capa original:** `geonode:mmayafuentedevida_eltorno`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_mmayafuentedevida_eltorno`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mmayafuentedevida_eltorno)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:32720`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-63.529127, -18.085652, -63.404245, -17.923462]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmayafuentedevida_eltorno/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_mmayafuentedevida_eltorno) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mmayafuentedevida_eltorno`).
[^metadata]: Metadatos de geonode:mmayafuentedevida_eltorno en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmayafuentedevida_eltorno/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmayafuentedevida_eltorno/datapackage.json`).
