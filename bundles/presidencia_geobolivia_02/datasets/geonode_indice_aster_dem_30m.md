---
type: "Dataset"
title: "Indice de escenas del Modelo Digital de Elevación de ASTER (30 metros) para Bolivia"
description: "El mapa presenta la distribución de escenas del Modelo de Elevación Digital Global de ASTER (Global Digital Elevation Model - GDEM) que cubren territorio boliviano, creadas con una resolución espacial de 30 metros a partir de imágenes captadas por el sensor japonés Advanced Spaceborne Thermal Emisi…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_indice_aster_dem_30m"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_indice_aster_dem_30m)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_indice_aster_dem_30m/metadata.json"
    title: "Metadatos de geonode:indice_aster_dem_30m en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_indice_aster_dem_30m/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Indice de escenas del Modelo Digital de Elevación de ASTER (30 metros) para Bolivia"
    alt_label:
      - "geonode:indice_aster_dem_30m"
      - "geodatosbolivia_presidencia_geobolivia_geonode_indice_aster_dem_30m"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_indice_aster_dem_30m/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 5638
      sha256: "0afd0600c6e60814d58bb2a0dd881f0f85bb1b82e7c863c22b677ac299a01253"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_indice_aster_dem_30m/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 47733
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_indice_aster_dem_30m/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 31997
      sha256: "c3ba762075a9b9e911623c76299d81ffe4fee37b99478479396aa9dcb2a8f1a7"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_indice_aster_dem_30m/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_indice_aster_dem_30m/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_indice_aster_dem_30m/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-70.000139, -23.000139, -56.999861, -8.999861]
---

# Indice de escenas del Modelo Digital de Elevación de ASTER (30 metros) para Bolivia

El mapa presenta la distribución de escenas del Modelo de Elevación Digital Global de ASTER (Global Digital Elevation Model - GDEM) que cubren territorio boliviano, creadas con una resolución espacial de 30 metros a partir de imágenes captadas por el sensor japonés Advanced Spaceborne Thermal Emision and Reflection Radiometer, o ASTER GDEM a cargo de la NASA y el Ministerio de Economía, Comercio e Industria de Japón (METI). Las mismas se encuentran disponibles para su descarga en formato GeoTIFF con coordenadas geográficas latitud/longitud, disponibles a través de la sección Mapas Temáticos de la página web de GeoBolivia.

## Ficha técnica

- **Capa original:** `geonode:indice_aster_dem_30m`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_indice_aster_dem_30m`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_indice_aster_dem_30m)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 124
- **Extensión WGS84:** `[-70.000139, -23.000139, -56.999861, -8.999861]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_indice_aster_dem_30m/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_indice_aster_dem_30m) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_indice_aster_dem_30m`).
[^metadata]: Metadatos de geonode:indice_aster_dem_30m en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_indice_aster_dem_30m/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_indice_aster_dem_30m/datapackage.json`).
