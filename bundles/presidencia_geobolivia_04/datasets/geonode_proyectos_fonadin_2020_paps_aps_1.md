---
type: "Dataset"
title: "Proyectos Cofinanciados por el FONADIN a través de Convenios PAPS II_ APS-SA_ Bolivia"
description: "Esta capa de información geográfica muestra los proyectos cofinanciados por el FONADIN a través de los convenios de financiamiento Programa de Apoyo a la Política Sectorial para implementar la Estrategia Nacional de Desarrollo Integral con Coca (PAPS II) y programa de Apoyo Presupuestario Sectorial…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_proyectos_fonadin_2020_paps_aps_1"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_proyectos_fonadin_2020_paps_aps_1)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_proyectos_fonadin_2020_paps_aps_1/metadata.json"
    title: "Metadatos de geonode:proyectos_fonadin_2020_paps_aps_1 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_proyectos_fonadin_2020_paps_aps_1/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Proyectos Cofinanciados por el FONADIN a través de Convenios PAPS II_ APS-SA_ Bolivia"
    alt_label:
      - "geonode:proyectos_fonadin_2020_paps_aps_1"
      - "geodatosbolivia_presidencia_geobolivia_geonode_proyectos_fonadin_2020_paps_aps_1"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_proyectos_fonadin_2020_paps_aps_1/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 86065
      sha256: "b94e5526db2ffa93d40087524a8ef0a9560d0148ecf2bccdeb821689db179046"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_proyectos_fonadin_2020_paps_aps_1/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 767583
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_proyectos_fonadin_2020_paps_aps_1/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 62222
      sha256: "9428c109b15673c7c54993fc342d1d28fb5f79a52ee6c7ff4dcd610a2de733d8"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_proyectos_fonadin_2020_paps_aps_1/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_proyectos_fonadin_2020_paps_aps_1/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_proyectos_fonadin_2020_paps_aps_1/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-67.836661, -18.860643, -64.230844, -15.410977]
---

# Proyectos Cofinanciados por el FONADIN a través de Convenios PAPS II_ APS-SA_ Bolivia

Esta capa de información geográfica muestra los proyectos cofinanciados por el FONADIN a través de los convenios de financiamiento Programa de Apoyo a la Política Sectorial para implementar la Estrategia Nacional de Desarrollo Integral con Coca (PAPS II) y programa de Apoyo Presupuestario Sectorial de Seguridad Alimentaria (APS-SA). Información referencial de proyectos productivos y con precisión submetrica en caso de proyectos de infraestructura. En el caso de proyectos productivos muestra la localizacion de la comunidades beneficiadas y en el caso de proyectos de infraestructura se levanto las coordenadas a través de sistemas de posicionamiento global (GPS). Información obtenida del FONADIN a diciembre 2020.

## Ficha técnica

- **Capa original:** `geonode:proyectos_fonadin_2020_paps_aps_1`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_proyectos_fonadin_2020_paps_aps_1`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_proyectos_fonadin_2020_paps_aps_1)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 967
- **Extensión WGS84:** `[-67.836661, -18.860643, -64.230844, -15.410977]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_proyectos_fonadin_2020_paps_aps_1/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_proyectos_fonadin_2020_paps_aps_1) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_proyectos_fonadin_2020_paps_aps_1`).
[^metadata]: Metadatos de geonode:proyectos_fonadin_2020_paps_aps_1 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_proyectos_fonadin_2020_paps_aps_1/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_proyectos_fonadin_2020_paps_aps_1/datapackage.json`).
