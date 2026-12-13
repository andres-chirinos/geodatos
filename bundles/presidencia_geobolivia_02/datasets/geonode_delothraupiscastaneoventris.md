---
type: "Dataset"
title: "delothraupiscastaneoventris"
description: "Capa vectorial geonode:delothraupiscastaneoventris de GeoBolivia en Presidencia archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_delothraupiscastaneoventris"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_delothraupiscastaneoventris)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_delothraupiscastaneoventris/metadata.json"
    title: "Metadatos de geonode:delothraupiscastaneoventris en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_delothraupiscastaneoventris/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "delothraupiscastaneoventris"
    alt_label:
      - "geonode:delothraupiscastaneoventris"
      - "geodatosbolivia_presidencia_geobolivia_geonode_delothraupiscastaneoventris"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_delothraupiscastaneoventris/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 128999
      sha256: "ce95bc85cd33454317476c7f68c0e5fedf77d4d0c8744d4a28896085fbf86e18"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_delothraupiscastaneoventris/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 3201052
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_delothraupiscastaneoventris/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 138942
      sha256: "0b7c5a56340c0d89fa04e60fe871176cc385aabd137830042382b57894a33e2b"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_delothraupiscastaneoventris/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_delothraupiscastaneoventris/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_delothraupiscastaneoventris/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-77.708328, -17.933331, -63.974994, -7.099997]
---

# delothraupiscastaneoventris

Capa vectorial geonode:delothraupiscastaneoventris de GeoBolivia en Presidencia archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:delothraupiscastaneoventris`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_delothraupiscastaneoventris`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_delothraupiscastaneoventris)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 3276
- **Extensión WGS84:** `[-77.708328, -17.933331, -63.974994, -7.099997]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_delothraupiscastaneoventris/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_delothraupiscastaneoventris) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_delothraupiscastaneoventris`).
[^metadata]: Metadatos de geonode:delothraupiscastaneoventris en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_delothraupiscastaneoventris/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_delothraupiscastaneoventris/datapackage.json`).
