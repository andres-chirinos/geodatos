---
type: "Dataset"
title: "hypsiboascallipleura"
description: "Capa vectorial geonode:hypsiboascallipleura de GeoBolivia en Presidencia archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_hypsiboascallipleura"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_hypsiboascallipleura)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_hypsiboascallipleura/metadata.json"
    title: "Metadatos de geonode:hypsiboascallipleura en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_hypsiboascallipleura/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "hypsiboascallipleura"
    alt_label:
      - "geonode:hypsiboascallipleura"
      - "geodatosbolivia_presidencia_geobolivia_geonode_hypsiboascallipleura"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_hypsiboascallipleura/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 37697
      sha256: "b90a61c4c927e7127cc2980446a1e06094151c2b8af82eb9d93463985abb8cee"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_hypsiboascallipleura/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 782180
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_hypsiboascallipleura/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 61226
      sha256: "22f7987c204346a96c6e5578be0254174e94ecc51a6dc88c14d789bd16199401"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_hypsiboascallipleura/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_hypsiboascallipleura/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_hypsiboascallipleura/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.224994, -17.633331, -64.566661, -14.258331]
---

# hypsiboascallipleura

Capa vectorial geonode:hypsiboascallipleura de GeoBolivia en Presidencia archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:hypsiboascallipleura`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_hypsiboascallipleura`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_hypsiboascallipleura)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1288
- **Extensión WGS84:** `[-68.224994, -17.633331, -64.566661, -14.258331]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_hypsiboascallipleura/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_hypsiboascallipleura) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_hypsiboascallipleura`).
[^metadata]: Metadatos de geonode:hypsiboascallipleura en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_hypsiboascallipleura/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_hypsiboascallipleura/datapackage.json`).
