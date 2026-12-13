---
type: "Dataset"
title: "Municipios Declarados en Emergencia y/o Desastre al 05 febrero 2019_ Bolivia"
description: "El mapa muestra los 28 municipios declarados en emergencia y desastre en el territorio nacional producto de las lluvias fuertes, 18 están en desastre y 10 en emergencia, en 7 departamentos: La Paz, Beni, Cochabamba, Santa Cruz, Potosí, Chuquisaca y Tarija. Datos sobre la base de los reportes hidrol…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_municipios_afectados_mdef_05022019"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_municipios_afectados_mdef_05022019)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_municipios_afectados_mdef_05022019/metadata.json"
    title: "Metadatos de geonode:municipios_afectados_mdef_05022019 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_municipios_afectados_mdef_05022019/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Municipios Declarados en Emergencia y/o Desastre al 05 febrero 2019_ Bolivia"
    alt_label:
      - "geonode:municipios_afectados_mdef_05022019"
      - "geodatosbolivia_presidencia_geobolivia_geonode_municipios_afectados_mdef_05022019"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_municipios_afectados_mdef_05022019/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1130732
      sha256: "f75e9edf7fd27b58b018a6067201aabd211b72a5ac6df9f621e546b5c6f328d0"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_municipios_afectados_mdef_05022019/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2342251
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_municipios_afectados_mdef_05022019/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 112945
      sha256: "2d3b4903f926e8cc4f7c344965f1c5b00c2928f1bd136f5186164522859f3573"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_municipios_afectados_mdef_05022019/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_municipios_afectados_mdef_05022019/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_municipios_afectados_mdef_05022019/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.188898, -22.882762, -62.973807, -13.949214]
---

# Municipios Declarados en Emergencia y/o Desastre al 05 febrero 2019_ Bolivia

El mapa muestra los 28 municipios declarados en emergencia y desastre en el territorio nacional producto de las lluvias fuertes, 18 están en desastre y 10 en emergencia, en 7 departamentos: La Paz, Beni, Cochabamba, Santa Cruz, Potosí, Chuquisaca y Tarija. Datos sobre la base de los reportes hidrológicos y complementando con los meteorológicos emitidos por el SENAMHI y SNHN, el día 02/02/2019 los días domingo 03 febrero al martes 05 de febrero del 2019, se analiza lo siguiente: Existe riesgo por lluvias y tormentas eléctricas moderadas y fuertes, que generaran la subida de caudales en ríos como: Rocha, Ichilo, Chapare, Ivirgarzama, Chimore, Coroico, Zongo, Boopi, Alto Beni, Tipuani, Mapiri, Isiboro, Ichoa, Secure, Mamore, Ibare, Yacuma, Tijamuchi y Maniqui, Madre de dios, Cuevo, Parapeti, Tupiza y San Juan del oro. Información obtenida del reporte diario nacional de alerta de riesgos y afectación SINAGER-SAT Nº 17 del Viceministerio de Defensa Civil, a 05 de febrero del 2019.

## Ficha técnica

- **Capa original:** `geonode:municipios_afectados_mdef_05022019`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_municipios_afectados_mdef_05022019`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_municipios_afectados_mdef_05022019)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 28
- **Extensión WGS84:** `[-68.188898, -22.882762, -62.973807, -13.949214]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_municipios_afectados_mdef_05022019/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_municipios_afectados_mdef_05022019) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_municipios_afectados_mdef_05022019`).
[^metadata]: Metadatos de geonode:municipios_afectados_mdef_05022019 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_municipios_afectados_mdef_05022019/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_municipios_afectados_mdef_05022019/datapackage.json`).
