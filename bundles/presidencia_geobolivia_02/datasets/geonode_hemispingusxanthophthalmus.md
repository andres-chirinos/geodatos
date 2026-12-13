---
type: "Dataset"
title: "hemispingusxanthophthalmus"
description: "Capa vectorial geonode:hemispingusxanthophthalmus de GeoBolivia en Presidencia archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_hemispingusxanthophthalmus"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_hemispingusxanthophthalmus)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_hemispingusxanthophthalmus/metadata.json"
    title: "Metadatos de geonode:hemispingusxanthophthalmus en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_hemispingusxanthophthalmus/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "hemispingusxanthophthalmus"
    alt_label:
      - "geonode:hemispingusxanthophthalmus"
      - "geodatosbolivia_presidencia_geobolivia_geonode_hemispingusxanthophthalmus"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_hemispingusxanthophthalmus/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 50598
      sha256: "4bdcb118ad0cb50b5a82a6a63c41e301ae905acd175be6b1926e531db552c5fe"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_hemispingusxanthophthalmus/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1298490
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_hemispingusxanthophthalmus/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 63776
      sha256: "8e024a70c6f42b9281478ce732b7ab7afd7645cc4d014d5e409ec7d0008caaad"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_hemispingusxanthophthalmus/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_hemispingusxanthophthalmus/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_hemispingusxanthophthalmus/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-78.599995, -16.549998, -67.666661, -5.35833]
---

# hemispingusxanthophthalmus

Capa vectorial geonode:hemispingusxanthophthalmus de GeoBolivia en Presidencia archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:hemispingusxanthophthalmus`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_hemispingusxanthophthalmus`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_hemispingusxanthophthalmus)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 816
- **Extensión WGS84:** `[-78.599995, -16.549998, -67.666661, -5.35833]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_hemispingusxanthophthalmus/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_hemispingusxanthophthalmus) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_hemispingusxanthophthalmus`).
[^metadata]: Metadatos de geonode:hemispingusxanthophthalmus en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_hemispingusxanthophthalmus/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_hemispingusxanthophthalmus/datapackage.json`).
