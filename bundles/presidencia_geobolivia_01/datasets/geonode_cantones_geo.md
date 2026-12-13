---
type: "Dataset"
title: "Limites referenciales de cantones Bolivia"
description: "El mapa representa los límites referenciales de cantones en todo el territorio nacional, información que proviene de la delimitación realizada por la Ex Comisión Interinstitucional de Límites (Ex COMLIT), por los años 1997."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_cantones_geo"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_cantones_geo)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cantones_geo/metadata.json"
    title: "Metadatos de geonode:cantones_geo en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cantones_geo/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Limites referenciales de cantones Bolivia"
    alt_label:
      - "geonode:cantones_geo"
      - "geodatosbolivia_presidencia_geobolivia_geonode_cantones_geo"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_cantones_geo/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 6368171
      sha256: "7bcabb5b5bb74afaf894c82c8737e5be781d7488f9b8e5893de4597f1b2a54ac"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_cantones_geo/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 19200365
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_cantones_geo/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 1360057
      sha256: "dbeaa9b65576c260fec4aaaab37276f2ccdbf2b81cfdc7ec6f89609872eca2b4"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cantones_geo/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cantones_geo/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cantones_geo/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.64651, -22.90998, -57.455756, -9.671478]
---

# Limites referenciales de cantones Bolivia

El mapa representa los límites referenciales de cantones en todo el territorio nacional, información que proviene de la delimitación realizada por la Ex Comisión Interinstitucional de Límites (Ex COMLIT), por los años 1997.

## Ficha técnica

- **Capa original:** `geonode:cantones_geo`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_cantones_geo`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_cantones_geo)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1434
- **Extensión WGS84:** `[-69.64651, -22.90998, -57.455756, -9.671478]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cantones_geo/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_cantones_geo) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_cantones_geo`).
[^metadata]: Metadatos de geonode:cantones_geo en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cantones_geo/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cantones_geo/datapackage.json`).
