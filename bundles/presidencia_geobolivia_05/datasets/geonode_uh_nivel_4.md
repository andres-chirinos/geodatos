---
type: "Dataset"
title: "Unidades hidrograficas de Bolivia Nivel 4"
description: "Este mapa muestra la delimitación de unidades hidrográficas de Bolivia, tipo cuenca en un sistema jerárquico de nivel 4 (menor orden). En este trabajo se utilizaron técnicas de análisis espacial raster para la delimitación de acuerdo al método Pfafstetter para la división y codificación de unidades…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_uh_nivel_4"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_uh_nivel_4)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_uh_nivel_4/metadata.json"
    title: "Metadatos de geonode:uh_nivel_4 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_uh_nivel_4/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Unidades hidrograficas de Bolivia Nivel 4"
    alt_label:
      - "geonode:uh_nivel_4"
      - "geodatosbolivia_presidencia_geobolivia_geonode_uh_nivel_4"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_uh_nivel_4/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 43153198
      sha256: "22f03236b01feb1669b28bbe72a9c7141c812b59a18b2af7a7bbeacc3557a1e9"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_uh_nivel_4/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 95042919
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_uh_nivel_4/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 5020670
      sha256: "9e08e66d8e81ba88748ccb0d232c8effd01121ff579406bb0430eba1b8b2610e"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_uh_nivel_4/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_uh_nivel_4/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_uh_nivel_4/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644412, -22.906219, -57.454433, -9.669631]
---

# Unidades hidrograficas de Bolivia Nivel 4

Este mapa muestra la delimitación de unidades hidrográficas de Bolivia, tipo cuenca en un sistema jerárquico de nivel 4 (menor orden). En este trabajo se utilizaron técnicas de análisis espacial raster para la delimitación de acuerdo al método Pfafstetter para la división y codificación de unidades hidrográficas. Las mismas que se generaron con el uso de sistemas de información geográfica (SIG), modelos digitales de elevación (DEM) y redes de drenaje para la obtención de los watersheds o cuencas. Este proceso comienza con la determinación del río principal, selección de cuatro redes de drenaje de mayor tamaño para la generación de dichas cuencas en formato raster para posteriormente ser convertida en vector. Elaborado por el Viceministerio de Recursos Hídricos y Riego (VRHR) y el Programa de Desarrollo Agropecuario Sustentable (PROAGRO)  en el año 2010 a escala 1: 250000.

## Ficha técnica

- **Capa original:** `geonode:uh_nivel_4`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_uh_nivel_4`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_uh_nivel_4)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 329
- **Extensión WGS84:** `[-69.644412, -22.906219, -57.454433, -9.669631]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_uh_nivel_4/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_uh_nivel_4) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_uh_nivel_4`).
[^metadata]: Metadatos de geonode:uh_nivel_4 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_uh_nivel_4/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_uh_nivel_4/datapackage.json`).
