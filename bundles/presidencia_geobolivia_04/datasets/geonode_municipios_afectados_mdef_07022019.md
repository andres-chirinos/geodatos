---
type: "Dataset"
title: "Población Afectada por Municipios a Causa de Lluvias al 07 de febrero 2019_ Bolivia"
description: "El mapa muestra la población afectada y damnificada en 29 municipios de 8 departamentos:Potosí, Santa Cruz, Tarija, Cochabamba, Chuquisaca, La Paz, Beni y Oruro, afectados por fuertes lluvias en el territorio nacional, haciendo un total de: 5.659 familias afectadas, 2.030 familias damnificadas, 2.3…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_municipios_afectados_mdef_07022019"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_municipios_afectados_mdef_07022019)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_municipios_afectados_mdef_07022019/metadata.json"
    title: "Metadatos de geonode:municipios_afectados_mdef_07022019 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_municipios_afectados_mdef_07022019/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Población Afectada por Municipios a Causa de Lluvias al 07 de febrero 2019_ Bolivia"
    alt_label:
      - "geonode:municipios_afectados_mdef_07022019"
      - "geodatosbolivia_presidencia_geobolivia_geonode_municipios_afectados_mdef_07022019"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_municipios_afectados_mdef_07022019/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1309238
      sha256: "4500302ea59ebe2accacf980accdb84da2ed6c0f15d8be784b9516e8d504270c"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_municipios_afectados_mdef_07022019/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2577578
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_municipios_afectados_mdef_07022019/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 113203
      sha256: "4e2966ce2b85cb2ab69c7ac20fcaa798689918f1b3a380c010ec55dffee31879"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_municipios_afectados_mdef_07022019/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_municipios_afectados_mdef_07022019/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_municipios_afectados_mdef_07022019/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.088142, -22.56565, -63.340756, -12.003533]
---

# Población Afectada por Municipios a Causa de Lluvias al 07 de febrero 2019_ Bolivia

El mapa muestra la población afectada y damnificada en 29 municipios de 8 departamentos:Potosí, Santa Cruz, Tarija, Cochabamba, Chuquisaca, La Paz, Beni y Oruro, afectados por fuertes lluvias en el territorio nacional, haciendo un total de: 5.659 familias afectadas, 2.030 familias damnificadas, 2.349 hectáreas de cultivos perdidos, 59 viviendas destruidas, 19 personas fallecidas y 11 personas desaparecidas, reportados hasta el 07 de febrero del presente año. Información obtenida del reporte diario nacional de alerta de riesgos y afectación SINAGER-SAT Nº 19 del Viceministerio de Defensa Civil, a 07 de febrero del 2019.

## Ficha técnica

- **Capa original:** `geonode:municipios_afectados_mdef_07022019`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_municipios_afectados_mdef_07022019`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_municipios_afectados_mdef_07022019)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 29
- **Extensión WGS84:** `[-68.088142, -22.56565, -63.340756, -12.003533]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_municipios_afectados_mdef_07022019/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_municipios_afectados_mdef_07022019) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_municipios_afectados_mdef_07022019`).
[^metadata]: Metadatos de geonode:municipios_afectados_mdef_07022019 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_municipios_afectados_mdef_07022019/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_municipios_afectados_mdef_07022019/datapackage.json`).
