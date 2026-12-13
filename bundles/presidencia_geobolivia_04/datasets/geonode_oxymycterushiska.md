---
type: "Dataset"
title: "oxymycterushiska"
description: "Capa vectorial geonode:oxymycterushiska de GeoBolivia en Presidencia archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_oxymycterushiska"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_oxymycterushiska)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_oxymycterushiska/metadata.json"
    title: "Metadatos de geonode:oxymycterushiska en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_oxymycterushiska/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "oxymycterushiska"
    alt_label:
      - "geonode:oxymycterushiska"
      - "geodatosbolivia_presidencia_geobolivia_geonode_oxymycterushiska"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_oxymycterushiska/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 181351
      sha256: "0ab8c60c41c0f278e833fa5d1a050a81bab94422c3e22000f651ea98b1f1374c"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_oxymycterushiska/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 4792065
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_oxymycterushiska/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 231770
      sha256: "dd0be371c03acc4b88d3580aec98120380c6ef0d6563d020dffb7c67151dc80d"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_oxymycterushiska/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_oxymycterushiska/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_oxymycterushiska/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-70.533328, -19.816665, -62.699994, -13.508331]
---

# oxymycterushiska

Capa vectorial geonode:oxymycterushiska de GeoBolivia en Presidencia archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:oxymycterushiska`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_oxymycterushiska`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_oxymycterushiska)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 5392
- **Extensión WGS84:** `[-70.533328, -19.816665, -62.699994, -13.508331]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_oxymycterushiska/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_oxymycterushiska) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_oxymycterushiska`).
[^metadata]: Metadatos de geonode:oxymycterushiska en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_oxymycterushiska/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_oxymycterushiska/datapackage.json`).
