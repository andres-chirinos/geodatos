---
type: "Dataset"
title: "nasaferruginea"
description: "Capa vectorial geonode:nasaferruginea de GeoBolivia en Presidencia archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_nasaferruginea"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_nasaferruginea)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_nasaferruginea/metadata.json"
    title: "Metadatos de geonode:nasaferruginea en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_nasaferruginea/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "nasaferruginea"
    alt_label:
      - "geonode:nasaferruginea"
      - "geodatosbolivia_presidencia_geobolivia_geonode_nasaferruginea"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_nasaferruginea/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 48622
      sha256: "04f0ea47a9a2d4311919c827a85a8e2d673424441975f74f58270258ca9424bb"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_nasaferruginea/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1413780
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_nasaferruginea/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 87714
      sha256: "66255a67ec2978eebd7c909c1050b83c063a60fa7a0347a7fbc0835610fd3bdf"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_nasaferruginea/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_nasaferruginea/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_nasaferruginea/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-72.274994, -15.216664, -68.499994, -12.308331]
---

# nasaferruginea

Capa vectorial geonode:nasaferruginea de GeoBolivia en Presidencia archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:nasaferruginea`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_nasaferruginea`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_nasaferruginea)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1148
- **Extensión WGS84:** `[-72.274994, -15.216664, -68.499994, -12.308331]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_nasaferruginea/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_nasaferruginea) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_nasaferruginea`).
[^metadata]: Metadatos de geonode:nasaferruginea en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_nasaferruginea/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_nasaferruginea/datapackage.json`).
