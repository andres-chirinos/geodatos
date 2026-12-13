---
type: "Dataset"
title: "oryzomyskeaysi"
description: "Capa vectorial geonode:oryzomyskeaysi de GeoBolivia en Presidencia archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_oryzomyskeaysi"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_oryzomyskeaysi)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_oryzomyskeaysi/metadata.json"
    title: "Metadatos de geonode:oryzomyskeaysi en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_oryzomyskeaysi/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "oryzomyskeaysi"
    alt_label:
      - "geonode:oryzomyskeaysi"
      - "geodatosbolivia_presidencia_geobolivia_geonode_oryzomyskeaysi"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_oryzomyskeaysi/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 101841
      sha256: "d5b1305af405acd89ced943fa4f6321dfc72fc35e5824810df25e04e6203eb42"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_oryzomyskeaysi/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2470180
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_oryzomyskeaysi/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 113135
      sha256: "30b8b0b9bab3801a4dfa7df457b7aed44fa65ee0d4f55d84505ddc35f18d32c2"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_oryzomyskeaysi/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_oryzomyskeaysi/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_oryzomyskeaysi/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-78.416661, -18.674998, -63.591661, -5.691664]
---

# oryzomyskeaysi

Capa vectorial geonode:oryzomyskeaysi de GeoBolivia en Presidencia archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:oryzomyskeaysi`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_oryzomyskeaysi`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_oryzomyskeaysi)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 2116
- **Extensión WGS84:** `[-78.416661, -18.674998, -63.591661, -5.691664]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_oryzomyskeaysi/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_oryzomyskeaysi) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_oryzomyskeaysi`).
[^metadata]: Metadatos de geonode:oryzomyskeaysi en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_oryzomyskeaysi/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_oryzomyskeaysi/datapackage.json`).
