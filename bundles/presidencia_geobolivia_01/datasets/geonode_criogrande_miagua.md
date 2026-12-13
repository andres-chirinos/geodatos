---
type: "Dataset"
title: "Plan Director de la Cuenca Río Grande - Agua Potable 2018 (Mi Agua)_ Bolivia"
description: "El mapa muestra la georreferenciación e información relevante de los proyectos de Agua Potable 2018 (MI AGUA) en el marco del Plan Director de la Cuenca del Río Grande, con un total de 466 proyectos. Dato del Viceministerio de Recursos Hídricos y Riego a marzo 2018."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_criogrande_miagua"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_criogrande_miagua)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criogrande_miagua/metadata.json"
    title: "Metadatos de geonode:criogrande_miagua en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criogrande_miagua/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director de la Cuenca Río Grande - Agua Potable 2018 (Mi Agua)_ Bolivia"
    alt_label:
      - "geonode:criogrande_miagua"
      - "geodatosbolivia_presidencia_geobolivia_geonode_criogrande_miagua"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_criogrande_miagua/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 38124
      sha256: "b7198fa67eb108e09b796783083b206108d4338a5714e3ebd1cab1736d2b55d4"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_criogrande_miagua/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 210874
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_criogrande_miagua/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 55584
      sha256: "65ad679e069899a2b99b56bb62a380741facd41dedb86e5d846def98703f5a69"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criogrande_miagua/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criogrande_miagua/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criogrande_miagua/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.764528, -20.024357, -62.553419, -16.524208]
---

# Plan Director de la Cuenca Río Grande - Agua Potable 2018 (Mi Agua)_ Bolivia

El mapa muestra la georreferenciación e información relevante de los proyectos de Agua Potable 2018 (MI AGUA) en el marco del Plan Director de la Cuenca del Río Grande, con un total de 466 proyectos. Dato del Viceministerio de Recursos Hídricos y Riego a marzo 2018.

## Ficha técnica

- **Capa original:** `geonode:criogrande_miagua`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_criogrande_miagua`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_criogrande_miagua)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 466
- **Extensión WGS84:** `[-66.764528, -20.024357, -62.553419, -16.524208]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criogrande_miagua/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_criogrande_miagua) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_criogrande_miagua`).
[^metadata]: Metadatos de geonode:criogrande_miagua en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criogrande_miagua/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criogrande_miagua/datapackage.json`).
