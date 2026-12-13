---
type: "Dataset"
title: "PDC Cuenca Alta del río La Paz - Límite de Cuenca y Transvase"
description: "Este mapa muestra la delimitación del área de estudio, Corresponde a la delimitación de cuencas nivel 6, generada por el Viceministerio de Recursos Hídricos y Riego. Este dato fue obtenido de su geoportal del Ministerio de Medio Ambiente y Agua en fecha septiembre del 2022."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_cuenca_rio_lapaz_trasvase"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_cuenca_rio_lapaz_trasvase)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cuenca_rio_lapaz_trasvase/metadata.json"
    title: "Metadatos de geonode:cuenca_rio_lapaz_trasvase en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cuenca_rio_lapaz_trasvase/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "PDC Cuenca Alta del río La Paz - Límite de Cuenca y Transvase"
    alt_label:
      - "geonode:cuenca_rio_lapaz_trasvase"
      - "geodatosbolivia_presidencia_geobolivia_geonode_cuenca_rio_lapaz_trasvase"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_cuenca_rio_lapaz_trasvase/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 16103
      sha256: "45a138322e38bb09648f1598736094a8716f64d70e65a961f0f045bd0614fc74"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_cuenca_rio_lapaz_trasvase/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 106524
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_cuenca_rio_lapaz_trasvase/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 33929
      sha256: "32aa4fd295b6fc061a272159a8680a7fbc47fdf86f2861b51f91d4d14459d1a1"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cuenca_rio_lapaz_trasvase/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cuenca_rio_lapaz_trasvase/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cuenca_rio_lapaz_trasvase/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.191667, -16.835, -67.6625, -16.264167]
---

# PDC Cuenca Alta del río La Paz - Límite de Cuenca y Transvase

Este mapa muestra la delimitación del área de estudio, Corresponde a la delimitación de cuencas nivel 6, generada por el Viceministerio de Recursos Hídricos y Riego. Este dato fue obtenido de su geoportal del Ministerio de Medio Ambiente y Agua en fecha septiembre del 2022.

## Ficha técnica

- **Capa original:** `geonode:cuenca_rio_lapaz_trasvase`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_cuenca_rio_lapaz_trasvase`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_cuenca_rio_lapaz_trasvase)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 3
- **Extensión WGS84:** `[-68.191667, -16.835, -67.6625, -16.264167]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cuenca_rio_lapaz_trasvase/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_cuenca_rio_lapaz_trasvase) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_cuenca_rio_lapaz_trasvase`).
[^metadata]: Metadatos de geonode:cuenca_rio_lapaz_trasvase en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cuenca_rio_lapaz_trasvase/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cuenca_rio_lapaz_trasvase/datapackage.json`).
