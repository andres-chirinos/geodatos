---
type: "Dataset"
title: "gastrothecalauzuricae"
description: "Capa vectorial geonode:gastrothecalauzuricae de GeoBolivia en Presidencia archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_gastrothecalauzuricae"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_gastrothecalauzuricae)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_gastrothecalauzuricae/metadata.json"
    title: "Metadatos de geonode:gastrothecalauzuricae en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_gastrothecalauzuricae/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "gastrothecalauzuricae"
    alt_label:
      - "geonode:gastrothecalauzuricae"
      - "geodatosbolivia_presidencia_geobolivia_geonode_gastrothecalauzuricae"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_gastrothecalauzuricae/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3062
      sha256: "e3e06f37e17086ae4b49cacd5e72e06e7196a4bc4a57b07ae0679b7a70fae806"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_gastrothecalauzuricae/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 4440
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_gastrothecalauzuricae/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 19122
      sha256: "9010097c72f80ce2b421e8dd2183ee1781edd03df4ea8bb040a60e3733792e5c"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_gastrothecalauzuricae/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_gastrothecalauzuricae/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_gastrothecalauzuricae/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-64.799994, -17.808331, -64.708327, -17.716664]
---

# gastrothecalauzuricae

Capa vectorial geonode:gastrothecalauzuricae de GeoBolivia en Presidencia archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:gastrothecalauzuricae`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_gastrothecalauzuricae`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_gastrothecalauzuricae)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 4
- **Extensión WGS84:** `[-64.799994, -17.808331, -64.708327, -17.716664]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_gastrothecalauzuricae/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_gastrothecalauzuricae) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_gastrothecalauzuricae`).
[^metadata]: Metadatos de geonode:gastrothecalauzuricae en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_gastrothecalauzuricae/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_gastrothecalauzuricae/datapackage.json`).
