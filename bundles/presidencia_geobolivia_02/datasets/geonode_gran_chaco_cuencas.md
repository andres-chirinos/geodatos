---
type: "Dataset"
title: "Mapa de cuencas hidrograficas de la macroregion del chaco boliviano_ 2006"
description: "El mapa muestra las cuencas hidrográficas que drenan el chaco boliviano, áreas en las cuales todos los ríos drenan hacia un único punto de salida, clasificadas en: grandes cuencas, cuencas y subcuencas. De las cuales se estima un aproximado de 57.207 cursos de agua que atraviesan la mancomunidad de…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_gran_chaco_cuencas"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_gran_chaco_cuencas)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_gran_chaco_cuencas/metadata.json"
    title: "Metadatos de geonode:gran_chaco_cuencas en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_gran_chaco_cuencas/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de cuencas hidrograficas de la macroregion del chaco boliviano_ 2006"
    alt_label:
      - "geonode:gran_chaco_cuencas"
      - "geodatosbolivia_presidencia_geobolivia_geonode_gran_chaco_cuencas"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_gran_chaco_cuencas/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 386712
      sha256: "ac461a2915f7e3682e6e673e54958695f1089c604566a8ccc1e197bd3e89383e"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_gran_chaco_cuencas/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1031572
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_gran_chaco_cuencas/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 140363
      sha256: "c45941ce7233b6a54d35a4df39d15ab1d5a1ae02a55befce6c4fa9e52b3ccdd3"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_gran_chaco_cuencas/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_gran_chaco_cuencas/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_gran_chaco_cuencas/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-64.441418, -22.338038, -58.773683, -18.00804]
---

# Mapa de cuencas hidrograficas de la macroregion del chaco boliviano_ 2006

El mapa muestra las cuencas hidrográficas que drenan el chaco boliviano, áreas en las cuales todos los ríos drenan hacia un único punto de salida, clasificadas en: grandes cuencas, cuencas y subcuencas. De las cuales se estima un aproximado de 57.207 cursos de agua que atraviesan la mancomunidad del chaco, el mayor porcentaje de ellos ubicados en la faja subandina (ríos permanentes) mientras que los ríos intermitentes se distribuyen a lo largo de toda la región transportando agua únicamente durante periodos cortos.Elaborado por el proyecto "Plan de ordenamiento territorial del chaco boliviano" (PLANCHACO) en el año 2006, producto del esfuerzo del Estado Boliviano, a través del Ministerio de Planificación del Desarrollo, mediante el Viceministerio de Planificación Territorial y Medio Ambiente en coordinación con la Mancomunidad de Municipios del Chaco Boliviano (MANCHABOL) con el apoyo financiero del PNUD.

## Ficha técnica

- **Capa original:** `geonode:gran_chaco_cuencas`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_gran_chaco_cuencas`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_gran_chaco_cuencas)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 82
- **Extensión WGS84:** `[-64.441418, -22.338038, -58.773683, -18.00804]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_gran_chaco_cuencas/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_gran_chaco_cuencas) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_gran_chaco_cuencas`).
[^metadata]: Metadatos de geonode:gran_chaco_cuencas en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_gran_chaco_cuencas/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_gran_chaco_cuencas/datapackage.json`).
