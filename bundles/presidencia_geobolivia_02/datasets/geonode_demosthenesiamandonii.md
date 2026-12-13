---
type: "Dataset"
title: "demosthenesiamandonii"
description: "Capa vectorial geonode:demosthenesiamandonii de GeoBolivia en Presidencia archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_demosthenesiamandonii"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_demosthenesiamandonii)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_demosthenesiamandonii/metadata.json"
    title: "Metadatos de geonode:demosthenesiamandonii en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_demosthenesiamandonii/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "demosthenesiamandonii"
    alt_label:
      - "geonode:demosthenesiamandonii"
      - "geodatosbolivia_presidencia_geobolivia_geonode_demosthenesiamandonii"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_demosthenesiamandonii/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 81426
      sha256: "8b67f8a19d13daeb089590edcf2c1c2ade805a18cc9991be22f5432b90a32819"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_demosthenesiamandonii/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2146228
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_demosthenesiamandonii/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 103221
      sha256: "dfbd6994bae10fac5c6346cdca34f67e61eaff2f141cd7ce7622ff290b2d5d5b"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_demosthenesiamandonii/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_demosthenesiamandonii/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_demosthenesiamandonii/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-73.424994, -17.749998, -64.624994, -12.308331]
---

# demosthenesiamandonii

Capa vectorial geonode:demosthenesiamandonii de GeoBolivia en Presidencia archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:demosthenesiamandonii`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_demosthenesiamandonii`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_demosthenesiamandonii)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 2532
- **Extensión WGS84:** `[-73.424994, -17.749998, -64.624994, -12.308331]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_demosthenesiamandonii/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_demosthenesiamandonii) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_demosthenesiamandonii`).
[^metadata]: Metadatos de geonode:demosthenesiamandonii en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_demosthenesiamandonii/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_demosthenesiamandonii/datapackage.json`).
