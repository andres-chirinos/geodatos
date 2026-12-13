---
type: "Dataset"
title: "Planes de desmonte - PDM Bolivia_ 2012"
description: "La presente información geográfica muestra los planes de desmonte ( PDM ) o tala de bosques controladas en Bolivia, definidos como el corte y desalojo de la vegetación arbustiva y arbórea, realizado en forma mecanizada o manual, en tierras con cobertura boscosa aptas para diversos usos, acorde con…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_pdm"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_pdm)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_pdm/metadata.json"
    title: "Metadatos de geonode:pdm en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_pdm/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Planes de desmonte - PDM Bolivia_ 2012"
    alt_label:
      - "geonode:pdm"
      - "geodatosbolivia_presidencia_geobolivia_geonode_pdm"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_pdm/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1856624
      sha256: "079f5d3d3e5dd24d23e83a286dd0326da74504da0f27af6f394c6e753de55f73"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_pdm/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 6810377
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_pdm/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 429648
      sha256: "d909422c556247f821896e5ec4f7f3d36795c89b1f82f30f1dab9cd9cda04789"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_pdm/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_pdm/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_pdm/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.439206, -22.730196, -57.604395, -10.17255]
---

# Planes de desmonte - PDM Bolivia_ 2012

La presente información geográfica muestra los planes de desmonte ( PDM ) o tala de bosques controladas en Bolivia, definidos como el corte y desalojo de la vegetación arbustiva y arbórea, realizado en forma mecanizada o manual, en tierras con cobertura boscosa aptas para diversos usos, acorde con el plan de ordenamiento predial. Dichos productos pueden ser trozados y comercializados, o quemados en forma controlada en el lugar. Información actualizada y supervisada por la Autoridad de Fiscalización y Control Social de Bosques y Tierra (ABT ) hasta junio de 2012.

## Ficha técnica

- **Capa original:** `geonode:pdm`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_pdm`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_pdm)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 11168
- **Extensión WGS84:** `[-69.439206, -22.730196, -57.604395, -10.17255]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_pdm/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_pdm) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_pdm`).
[^metadata]: Metadatos de geonode:pdm en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_pdm/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_pdm/datapackage.json`).
