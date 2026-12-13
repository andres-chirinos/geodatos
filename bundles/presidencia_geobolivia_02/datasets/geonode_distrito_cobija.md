---
type: "Dataset"
title: "distrito_cobija"
description: "Capa vectorial geonode:distrito_cobija de GeoBolivia en Presidencia archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_distrito_cobija"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_distrito_cobija)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_distrito_cobija/metadata.json"
    title: "Metadatos de geonode:distrito_cobija en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_distrito_cobija/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "distrito_cobija"
    alt_label:
      - "geonode:distrito_cobija"
      - "geodatosbolivia_presidencia_geobolivia_geonode_distrito_cobija"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_distrito_cobija/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 11044
      sha256: "95a5c52e7cd251a4c03e24e9eba8325a87d84b65df2541b99ae551118555a08d"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_distrito_cobija/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 20894
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_distrito_cobija/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 26790
      sha256: "1fbc93a4c042999a0125ab4ea977ff619cc0deae012ebe94f14961385264ba13"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_distrito_cobija/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_distrito_cobija/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_distrito_cobija/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.808172, -11.148721, -68.747922, -10.997087]
---

# distrito_cobija

Capa vectorial geonode:distrito_cobija de GeoBolivia en Presidencia archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:distrito_cobija`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_distrito_cobija`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_distrito_cobija)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 10
- **Extensión WGS84:** `[-68.808172, -11.148721, -68.747922, -10.997087]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_distrito_cobija/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_distrito_cobija) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_distrito_cobija`).
[^metadata]: Metadatos de geonode:distrito_cobija en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_distrito_cobija/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_distrito_cobija/datapackage.json`).
