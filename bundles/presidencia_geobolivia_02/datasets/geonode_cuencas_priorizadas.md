---
type: "Dataset"
title: "PDC Cuenca Alta del río La Paz - Cuencas Hidrográficas Priorizadas"
description: "La capa de Microcuencas priorizadas, representa el resultado del proceso de priorización mediante análisis multicriterio y proceso de concertación social dentro del Plan Director de la cuenca La Paz, se priorizaron 5 microcuencas para lo cual se tomó como información base la delimitación de Unidade…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_cuencas_priorizadas"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_cuencas_priorizadas)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cuencas_priorizadas/metadata.json"
    title: "Metadatos de geonode:cuencas_priorizadas en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cuencas_priorizadas/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "PDC Cuenca Alta del río La Paz - Cuencas Hidrográficas Priorizadas"
    alt_label:
      - "geonode:cuencas_priorizadas"
      - "geodatosbolivia_presidencia_geobolivia_geonode_cuencas_priorizadas"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_cuencas_priorizadas/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 14426
      sha256: "23ca7cc100a2bee6fd1e12ba43ef7bbcf46c789b67c9009bf3f7e89721e546b3"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_cuencas_priorizadas/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 97375
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_cuencas_priorizadas/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 37464
      sha256: "0e6ac561177d090d0f720da12ea12aa76391e2a8bb063493e5e1aeb260e721d3"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cuencas_priorizadas/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cuencas_priorizadas/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cuencas_priorizadas/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.186667, -16.828333, -67.830833, -16.299167]
---

# PDC Cuenca Alta del río La Paz - Cuencas Hidrográficas Priorizadas

La capa de Microcuencas priorizadas, representa el resultado del proceso de priorización mediante análisis multicriterio y proceso de concertación social dentro del Plan Director de la cuenca La Paz, se priorizaron 5 microcuencas para lo cual se tomó como información base la delimitación de Unidades Hidrográficas Pfastetter Nivel 7 y 8 del Proyecto Bolivia WATCH, dadas las condiciones hidro sociales de las microcuencas, se conjugaron ambas unidades hidrográficas de los niveles 7 y 8. Esta información fue generada el año 2022. Este dato fue obtenido de su geoportal del Ministerio de Medio Ambiente y Agua en fecha septiembre del 2022.

## Ficha técnica

- **Capa original:** `geonode:cuencas_priorizadas`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_cuencas_priorizadas`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_cuencas_priorizadas)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 5
- **Extensión WGS84:** `[-68.186667, -16.828333, -67.830833, -16.299167]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cuencas_priorizadas/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_cuencas_priorizadas) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_cuencas_priorizadas`).
[^metadata]: Metadatos de geonode:cuencas_priorizadas en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cuencas_priorizadas/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cuencas_priorizadas/datapackage.json`).
