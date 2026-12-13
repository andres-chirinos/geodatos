---
type: "Dataset"
title: "Producción de Amaranto en el Departamento de La Paz"
description: "Las zonas de producción de este cultivo se ubican entre las zonas de los Yungas del Norte y los Valles Cerrados del Departamento. La zona de mayor producción potencial se ubica en la zona de los Yungas del Norte, al sur-este principalmente. Otra zona con potencial productivo se ubica al norte de…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_amaranto"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_amaranto)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_amaranto/metadata.json"
    title: "Metadatos de geonode:amaranto en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_amaranto/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Producción de Amaranto en el Departamento de La Paz"
    alt_label:
      - "geonode:amaranto"
      - "geodatosbolivia_presidencia_geobolivia_geonode_amaranto"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_amaranto/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 268841
      sha256: "e8ff339c7c210807c967df380d22e29122ee86735132f733a7ba1648cdb68796"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_amaranto/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 519487
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_amaranto/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 71009
      sha256: "9a43a9a6257db04a1ad53a152dc281e4d34e39120e2eda4d01b13c7c112cef33"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_amaranto/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_amaranto/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_amaranto/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.211963, -17.312575, -66.732113, -13.950867]
---

# Producción de Amaranto en el Departamento de La Paz

Las zonas de producción de este cultivo se ubican entre las zonas de los Yungas del Norte y los Valles Cerrados del Departamento. La zona de mayor producción potencial se ubica en la zona de los Yungas del Norte, al sur-este principalmente. Otra zona con potencial productivo se ubica al norte de la zona de los Yungas del Norte. Los municipios de Irupana e Inquisivi, representan los municipios con mayor producción de Amaranto, haciendo el 98,01 % del total.

## Ficha técnica

- **Capa original:** `geonode:amaranto`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_amaranto`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_amaranto)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 6
- **Extensión WGS84:** `[-69.211963, -17.312575, -66.732113, -13.950867]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_amaranto/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_amaranto) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_amaranto`).
[^metadata]: Metadatos de geonode:amaranto en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_amaranto/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_amaranto/datapackage.json`).
