---
type: "Dataset"
title: "escarpe_de_terrazawgs84"
description: "Capa vectorial geonode:escarpe_de_terrazawgs84 de GeoBolivia en Presidencia archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_escarpe_de_terrazawgs84"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_escarpe_de_terrazawgs84)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_escarpe_de_terrazawgs84/metadata.json"
    title: "Metadatos de geonode:escarpe_de_terrazawgs84 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_escarpe_de_terrazawgs84/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "escarpe_de_terrazawgs84"
    alt_label:
      - "geonode:escarpe_de_terrazawgs84"
      - "geodatosbolivia_presidencia_geobolivia_geonode_escarpe_de_terrazawgs84"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_escarpe_de_terrazawgs84/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 118571
      sha256: "211878e7411fdb20b54162cd715c324cde3d6506dc2f41aac1a2c5345b117921"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_escarpe_de_terrazawgs84/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 301872
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_escarpe_de_terrazawgs84/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 43007
      sha256: "ac680196662f19ae448f9bca1960096694d352a9c7e0cc2e8242eb4ec1e27954"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_escarpe_de_terrazawgs84/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_escarpe_de_terrazawgs84/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_escarpe_de_terrazawgs84/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.159154, -16.477999, -68.08552, -16.431876]
---

# escarpe_de_terrazawgs84

Capa vectorial geonode:escarpe_de_terrazawgs84 de GeoBolivia en Presidencia archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:escarpe_de_terrazawgs84`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_escarpe_de_terrazawgs84`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_escarpe_de_terrazawgs84)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 127
- **Extensión WGS84:** `[-68.159154, -16.477999, -68.08552, -16.431876]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_escarpe_de_terrazawgs84/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_escarpe_de_terrazawgs84) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_escarpe_de_terrazawgs84`).
[^metadata]: Metadatos de geonode:escarpe_de_terrazawgs84 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_escarpe_de_terrazawgs84/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_escarpe_de_terrazawgs84/datapackage.json`).
