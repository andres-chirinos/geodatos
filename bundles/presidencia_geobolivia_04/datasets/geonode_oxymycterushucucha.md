---
type: "Dataset"
title: "oxymycterushucucha"
description: "Capa vectorial geonode:oxymycterushucucha de GeoBolivia en Presidencia archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_oxymycterushucucha"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_oxymycterushucucha)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_oxymycterushucucha/metadata.json"
    title: "Metadatos de geonode:oxymycterushucucha en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_oxymycterushucucha/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "oxymycterushucucha"
    alt_label:
      - "geonode:oxymycterushucucha"
      - "geodatosbolivia_presidencia_geobolivia_geonode_oxymycterushucucha"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_oxymycterushucucha/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 12724
      sha256: "65a51005547371190b4cd2d7345846d30d5a69f9f149b71dcb8bd099b27d1ba7"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_oxymycterushucucha/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 223546
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_oxymycterushucucha/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 28578
      sha256: "f84e89c0569d6b331a5b7063a5a7b8a7e6935c8f896652c98ce827564d7fc504"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_oxymycterushucucha/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_oxymycterushucucha/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_oxymycterushucucha/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-67.958327, -18.133331, -63.549994, -16.008331]
---

# oxymycterushucucha

Capa vectorial geonode:oxymycterushucucha de GeoBolivia en Presidencia archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:oxymycterushucucha`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_oxymycterushucucha`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_oxymycterushucucha)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 252
- **Extensión WGS84:** `[-67.958327, -18.133331, -63.549994, -16.008331]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_oxymycterushucucha/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_oxymycterushucucha) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_oxymycterushucucha`).
[^metadata]: Metadatos de geonode:oxymycterushucucha en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_oxymycterushucucha/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_oxymycterushucucha/datapackage.json`).
