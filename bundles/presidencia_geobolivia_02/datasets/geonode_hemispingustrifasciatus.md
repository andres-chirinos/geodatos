---
type: "Dataset"
title: "hemispingustrifasciatus"
description: "Capa vectorial geonode:hemispingustrifasciatus de GeoBolivia en Presidencia archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_hemispingustrifasciatus"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_hemispingustrifasciatus)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_hemispingustrifasciatus/metadata.json"
    title: "Metadatos de geonode:hemispingustrifasciatus en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_hemispingustrifasciatus/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "hemispingustrifasciatus"
    alt_label:
      - "geonode:hemispingustrifasciatus"
      - "geodatosbolivia_presidencia_geobolivia_geonode_hemispingustrifasciatus"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_hemispingustrifasciatus/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 77441
      sha256: "6e910bdaaa722cac72330941cde1b9252e3a0afa2949dd146330ac591846c814"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_hemispingustrifasciatus/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1712540
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_hemispingustrifasciatus/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 84647
      sha256: "02265638538851e4be043d0d56223ee4f551caf4076c3aff87a938bd32c7151b"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_hemispingustrifasciatus/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_hemispingustrifasciatus/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_hemispingustrifasciatus/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-76.441661, -17.599998, -65.058327, -9.366664]
---

# hemispingustrifasciatus

Capa vectorial geonode:hemispingustrifasciatus de GeoBolivia en Presidencia archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:hemispingustrifasciatus`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_hemispingustrifasciatus`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_hemispingustrifasciatus)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 2068
- **Extensión WGS84:** `[-76.441661, -17.599998, -65.058327, -9.366664]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_hemispingustrifasciatus/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_hemispingustrifasciatus) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_hemispingustrifasciatus`).
[^metadata]: Metadatos de geonode:hemispingustrifasciatus en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_hemispingustrifasciatus/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_hemispingustrifasciatus/datapackage.json`).
