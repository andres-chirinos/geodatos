---
type: "Dataset"
title: "Mapa de capacidad de uso mayor de la tierra - CUMAT Bolivia 2001"
description: "El mapa presenta la clasificación de tierras según su capacidad de uso (CUMAT) se basa en los efectos combinados de clima y las características permanentes de los suelos. capacidad productiva de la tierra, limitaciones en el uso de la tierra, riesgos de dañar el suelo y Requerimiento de manejo de l…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_cumat_2001"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_cumat_2001)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cumat_2001/metadata.json"
    title: "Metadatos de geonode:cumat_2001 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cumat_2001/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de capacidad de uso mayor de la tierra - CUMAT Bolivia 2001"
    alt_label:
      - "geonode:cumat_2001"
      - "geodatosbolivia_presidencia_geobolivia_geonode_cumat_2001"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_cumat_2001/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 4458934
      sha256: "b04cbedf97d6d518100838508346a7175639f268297ab1a5bbeea613f49e799e"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_cumat_2001/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 10874917
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_cumat_2001/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 1188569
      sha256: "29534d53421fa0c375324423ef24b4e46fadd6dcc5d2b0e0a50df2f3b0da8372"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cumat_2001/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cumat_2001/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cumat_2001/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-70.051158, -22.917177, -57.457901, -9.657808]
---

# Mapa de capacidad de uso mayor de la tierra - CUMAT Bolivia 2001

El mapa presenta la clasificación de tierras según su capacidad de uso (CUMAT) se basa en los efectos combinados de clima y las características permanentes de los suelos. capacidad productiva de la tierra, limitaciones en el uso de la tierra, riesgos de dañar el suelo y Requerimiento de manejo de los suelos. Esta clasificación, une a los suelos basándose en rasgos del terreno superficial y en las propiedades de los suelos que pueden ser evaluadas por observación y al tacto, clasificándolos en tres categorías de tierras, clases, subclases y unidades para Bolivia.

## Ficha técnica

- **Capa original:** `geonode:cumat_2001`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_cumat_2001`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_cumat_2001)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 180
- **Extensión WGS84:** `[-70.051158, -22.917177, -57.457901, -9.657808]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cumat_2001/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_cumat_2001) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_cumat_2001`).
[^metadata]: Metadatos de geonode:cumat_2001 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cumat_2001/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cumat_2001/datapackage.json`).
