---
type: "Dataset"
title: "Localización de Centros de Acogida SEDEGES, Departamento de La Paz 2018"
description: "El mapa muestra la ubicación de los centros de acogida que están a cargo de la Servicio Departamental de Gestión Social (SEDEGES) del Gobierno Autónomo Departamental de La Paz. El objetivo del SEDEGES es coadyuvar en la restitución de sus derechos de niñas, niños, adolescentes, jóvenes, mujeres, ad…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_centro_acogida_lpz2018"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_centro_acogida_lpz2018)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_centro_acogida_lpz2018/metadata.json"
    title: "Metadatos de geonode:centro_acogida_lpz2018 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_centro_acogida_lpz2018/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Localización de Centros de Acogida SEDEGES, Departamento de La Paz 2018"
    alt_label:
      - "geonode:centro_acogida_lpz2018"
      - "geodatosbolivia_presidencia_geobolivia_geonode_centro_acogida_lpz2018"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_centro_acogida_lpz2018/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 4849
      sha256: "dcb4f5f8454de68d391bded2eca92a607a8ae8ece06cb79b30f44a1d559b5848"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_centro_acogida_lpz2018/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 5706
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_centro_acogida_lpz2018/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 17996
      sha256: "a1aca4c40f18f71e2dccf52dfe314a64f5aeacd38fc7b691b34c3661e804e8d0"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_centro_acogida_lpz2018/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_centro_acogida_lpz2018/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_centro_acogida_lpz2018/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.29197, -16.5304, -67.73962, -16.39748]
---

# Localización de Centros de Acogida SEDEGES, Departamento de La Paz 2018

El mapa muestra la ubicación de los centros de acogida que están a cargo de la Servicio Departamental de Gestión Social (SEDEGES) del Gobierno Autónomo Departamental de La Paz. El objetivo del SEDEGES es coadyuvar en la restitución de sus derechos de niñas, niños, adolescentes, jóvenes, mujeres, adultos, personas adultas mayores y personas con discapacidad, brindando atención integral a través de la intervención de los equipos multidisciplinarios en Centros de Acogida, Institutos, Programas, Proyectos y otros servicios.  Información obtenida del SEDEGES a junio 2018.

## Ficha técnica

- **Capa original:** `geonode:centro_acogida_lpz2018`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_centro_acogida_lpz2018`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_centro_acogida_lpz2018)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 13
- **Extensión WGS84:** `[-68.29197, -16.5304, -67.73962, -16.39748]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_centro_acogida_lpz2018/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_centro_acogida_lpz2018) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_centro_acogida_lpz2018`).
[^metadata]: Metadatos de geonode:centro_acogida_lpz2018 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_centro_acogida_lpz2018/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_centro_acogida_lpz2018/datapackage.json`).
