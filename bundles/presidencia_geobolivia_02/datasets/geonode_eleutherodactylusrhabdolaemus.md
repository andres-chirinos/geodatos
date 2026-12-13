---
type: "Dataset"
title: "eleutherodactylusrhabdolaemus"
description: "Capa vectorial geonode:eleutherodactylusrhabdolaemus de GeoBolivia en Presidencia archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_eleutherodactylusrhabdolaemus"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_eleutherodactylusrhabdolaemus)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_eleutherodactylusrhabdolaemus/metadata.json"
    title: "Metadatos de geonode:eleutherodactylusrhabdolaemus en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_eleutherodactylusrhabdolaemus/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "eleutherodactylusrhabdolaemus"
    alt_label:
      - "geonode:eleutherodactylusrhabdolaemus"
      - "geodatosbolivia_presidencia_geobolivia_geonode_eleutherodactylusrhabdolaemus"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_eleutherodactylusrhabdolaemus/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 233913
      sha256: "126c1be38b95712c8deb008c3004948b0fe02b226d482635480953427c9fa83d"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_eleutherodactylusrhabdolaemus/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 7477036
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_eleutherodactylusrhabdolaemus/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 411282
      sha256: "15ebf66ea81e9e1d657f954e4db4c6a59e2bafbef28abb7a2a67fac16831f2ee"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_eleutherodactylusrhabdolaemus/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_eleutherodactylusrhabdolaemus/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_eleutherodactylusrhabdolaemus/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-75.974995, -18.274998, -63.533327, -9.174997]
---

# eleutherodactylusrhabdolaemus

Capa vectorial geonode:eleutherodactylusrhabdolaemus de GeoBolivia en Presidencia archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:eleutherodactylusrhabdolaemus`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_eleutherodactylusrhabdolaemus`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_eleutherodactylusrhabdolaemus)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 7884
- **Extensión WGS84:** `[-75.974995, -18.274998, -63.533327, -9.174997]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_eleutherodactylusrhabdolaemus/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_eleutherodactylusrhabdolaemus) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_eleutherodactylusrhabdolaemus`).
[^metadata]: Metadatos de geonode:eleutherodactylusrhabdolaemus en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_eleutherodactylusrhabdolaemus/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_eleutherodactylusrhabdolaemus/datapackage.json`).
