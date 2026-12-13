---
type: "Dataset"
title: "Hogares con Gas Licuado y/o Natural 2011, Bolivia"
description: "El mapa muestra el porcentaje de hogares que usan Gas Licuado y/o Gas Natural para cocinar, los departamentos con mayor porcentaje son: Santa Cruz, Cochabamba y La Paz, fue elaborado por el Instituto Nacional de Estadística con información de las Encuestas de Hogares 2011, a nivel departamental."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_hogar_gas2011"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_hogar_gas2011)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_hogar_gas2011/metadata.json"
    title: "Metadatos de geonode:hogar_gas2011 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_hogar_gas2011/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Hogares con Gas Licuado y/o Natural 2011, Bolivia"
    alt_label:
      - "geonode:hogar_gas2011"
      - "geodatosbolivia_presidencia_geobolivia_geonode_hogar_gas2011"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_hogar_gas2011/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2012285
      sha256: "2471986e7bc1e7674bb6b9b80f6fe758a09579ef5a25a547b56e66bca2b866e7"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_hogar_gas2011/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 4248419
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_hogar_gas2011/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 180386
      sha256: "821bebaf718574e777641c01b459221e458f5d67ee5054b128beab383375e7bb"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_hogar_gas2011/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_hogar_gas2011/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_hogar_gas2011/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.645246, -22.906568, -57.454434, -9.669633]
---

# Hogares con Gas Licuado y/o Natural 2011, Bolivia

El mapa muestra el porcentaje de hogares que usan Gas Licuado y/o Gas Natural para cocinar, los departamentos con mayor porcentaje son: Santa Cruz, Cochabamba y La Paz,  fue elaborado por el Instituto Nacional de Estadística con información de las Encuestas de Hogares 2011, a nivel departamental.

## Ficha técnica

- **Capa original:** `geonode:hogar_gas2011`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_hogar_gas2011`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_hogar_gas2011)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 9
- **Extensión WGS84:** `[-69.645246, -22.906568, -57.454434, -9.669633]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_hogar_gas2011/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_hogar_gas2011) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_hogar_gas2011`).
[^metadata]: Metadatos de geonode:hogar_gas2011 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_hogar_gas2011/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_hogar_gas2011/datapackage.json`).
