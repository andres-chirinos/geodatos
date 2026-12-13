---
type: "Dataset"
title: "PDC Cuenca Alta del río La Paz - Geología Estructural"
description: "El conjunto de datos Muestra las estructuras geológicas en la Cuenca Alta del Río de la Paz: fallas, anticlinales y sinclinales. Descripción por campo: • gml_id: Tipo de estructura Geológica • Estructra: Estructura Geológica"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_geologia_estructural"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_geologia_estructural)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_geologia_estructural/metadata.json"
    title: "Metadatos de geonode:geologia_estructural en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_geologia_estructural/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "PDC Cuenca Alta del río La Paz - Geología Estructural"
    alt_label:
      - "geonode:geologia_estructural"
      - "geodatosbolivia_presidencia_geobolivia_geonode_geologia_estructural"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_geologia_estructural/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 10392
      sha256: "a039858174c12edaf4cd02e482bd9d4e446126c92593b4f3dc347b454e716f7d"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_geologia_estructural/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 19410
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_geologia_estructural/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 36332
      sha256: "71cfe1a056e62f3da94104de9092ff7c50ce86350003398e5eeba92b716b1668"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_geologia_estructural/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_geologia_estructural/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_geologia_estructural/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.144979, -16.8325, -67.695667, -16.319238]
---

# PDC Cuenca Alta del río La Paz - Geología Estructural

El conjunto de datos Muestra las estructuras geológicas en la Cuenca Alta del Río de la Paz: fallas, anticlinales y sinclinales. Descripción por campo: • gml_id: Tipo de estructura Geológica • Estructra: Estructura Geológica

## Ficha técnica

- **Capa original:** `geonode:geologia_estructural`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_geologia_estructural`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_geologia_estructural)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 3
- **Extensión WGS84:** `[-68.144979, -16.8325, -67.695667, -16.319238]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_geologia_estructural/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_geologia_estructural) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_geologia_estructural`).
[^metadata]: Metadatos de geonode:geologia_estructural en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_geologia_estructural/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_geologia_estructural/datapackage.json`).
