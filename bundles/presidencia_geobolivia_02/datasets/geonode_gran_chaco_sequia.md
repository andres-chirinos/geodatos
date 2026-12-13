---
type: "Dataset"
title: "Mapa de amenaza de sequías de la macroregión del chaco boliviano_ 2006"
description: "El mapa muestra el grado de amenaza al primer y más grande adversario del chaco boliviano que es la sequía, fenómeno recurrente del clima, aunque se trata de una anomalía temporal se refiere a la insuficiente disponibilidad de agua en la región, la cual no cubre los requerimientos de agua para el u…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_gran_chaco_sequia"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_gran_chaco_sequia)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_gran_chaco_sequia/metadata.json"
    title: "Metadatos de geonode:gran_chaco_sequia en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_gran_chaco_sequia/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de amenaza de sequías de la macroregión del chaco boliviano_ 2006"
    alt_label:
      - "geonode:gran_chaco_sequia"
      - "geodatosbolivia_presidencia_geobolivia_geonode_gran_chaco_sequia"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_gran_chaco_sequia/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 5795109
      sha256: "fb7609cdcec73a85be512cde445371719afcc131a800b70c07cbd335347f7914"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_gran_chaco_sequia/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 21948860
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_gran_chaco_sequia/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 2667930
      sha256: "ee9bc6a5f688f7da3f9baccea0e840c6caa763a0954de1237315ad736f188134"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_gran_chaco_sequia/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_gran_chaco_sequia/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_gran_chaco_sequia/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-64.440655, -22.338128, -58.775032, -18.008522]
---

# Mapa de amenaza de sequías de la macroregión del chaco boliviano_ 2006

El mapa muestra el grado de amenaza al primer y más grande adversario del chaco boliviano que es la sequía, fenómeno recurrente del clima, aunque se trata de una anomalía temporal se refiere a la insuficiente disponibilidad de agua en la región, la cual no cubre los requerimientos de agua para el uso agropecuario y el consumo de la población. Para su estimación se determinó el número de meses con déficit hídrico, identificando 5 categorías de amenaza: muy alta, alta, media, baja y muy baja.Elaborado por el proyecto "Plan de ordenamiento territorial del chaco boliviano" (PLANCHACO) en el año 2006, producto del esfuerzo del Estado Boliviano, a través del Ministerio de Planificación del Desarrollo, mediante el Viceministerio de Planificación Territorial y Medio Ambiente en coordinación con la Mancomunidad de Municipios del Chaco Boliviano (MANCHABOL) con el apoyo financiero del PNUD.

## Ficha técnica

- **Capa original:** `geonode:gran_chaco_sequia`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_gran_chaco_sequia`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_gran_chaco_sequia)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 35765
- **Extensión WGS84:** `[-64.440655, -22.338128, -58.775032, -18.008522]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_gran_chaco_sequia/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_gran_chaco_sequia) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_gran_chaco_sequia`).
[^metadata]: Metadatos de geonode:gran_chaco_sequia en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_gran_chaco_sequia/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_gran_chaco_sequia/datapackage.json`).
