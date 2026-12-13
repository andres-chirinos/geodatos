---
type: "Dataset"
title: "Alerta de Riesgo de Inundación_ Deslizamiento_ Desbordes y Riadas por lluvias constantes 18 febrero 2019_ Bolivia"
description: "El mapa muestra los municipios con alerta de riesgo de inundación, deslizamiento, desbordes y riadas por lluvias constantes en el territorio nacional con categorías amarilla y naranja. Sobre la base de los reportes hidrológicos y complementando con los meteorológicos emitidos por el SENAMHI y SNHN,…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_municipios_alertariesgo_mdef_18022019"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_municipios_alertariesgo_mdef_18022019)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_municipios_alertariesgo_mdef_18022019/metadata.json"
    title: "Metadatos de geonode:municipios_alertariesgo_mdef_18022019 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_municipios_alertariesgo_mdef_18022019/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Alerta de Riesgo de Inundación_ Deslizamiento_ Desbordes y Riadas por lluvias constantes 18 febrero 2019_ Bolivia"
    alt_label:
      - "geonode:municipios_alertariesgo_mdef_18022019"
      - "geodatosbolivia_presidencia_geobolivia_geonode_municipios_alertariesgo_mdef_18022019"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_municipios_alertariesgo_mdef_18022019/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2670154
      sha256: "ca9c749c4189c6ec2ae7473d1465dd52a7897e132bb4e1bb118d0c435650147b"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_municipios_alertariesgo_mdef_18022019/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 6682664
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_municipios_alertariesgo_mdef_18022019/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 382120
      sha256: "4303e5dcbb4d644eb578551b74a50a5236b82ebddc6f8633264cde261e3639e5"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_municipios_alertariesgo_mdef_18022019/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_municipios_alertariesgo_mdef_18022019/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_municipios_alertariesgo_mdef_18022019/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.574748, -22.25236, -62.260665, -10.313477]
---

# Alerta de Riesgo de Inundación_ Deslizamiento_ Desbordes y Riadas por lluvias constantes 18 febrero 2019_ Bolivia

El mapa muestra los municipios con alerta de riesgo de inundación, deslizamiento, desbordes y riadas por lluvias constantes en el territorio nacional con categorías amarilla y naranja. Sobre la base de los reportes hidrológicos y complementando con los meteorológicos emitidos por el SENAMHI y SNHN, el día 18/02/2019, entre los días martes 19 al jueves 21 de febrero del 2019, se analiza lo siguiente: Existe riesgo por lluvias y tormentas eléctricas moderadas, generaran la subida de caudales en ríos como el rocha, ichilo, chapare, ivirgazama, chimore, coroico, zongo, boopi, alto beni, tipuani, mapiri, isiboro, ichoa, secure, mamore, ibare yacuma, tijamuchi y maniqui, madre de dios, cuevo, parapeti, tupiza y san juan del oro. Las cuales podría afectar a 96 municipios en los 9 departamentos, existen 61 municipios en alerta amarilla y 35 alerta naranja. Información obtenida del reporte diario nacional de alerta y afectación Nº 29 del Viceministerio de Defensa Civil a 20 de febrero de 2019. Alerta Amarilla: Cuando la proximidad de la ocurrencia de un evento adverso se encuentra en fase inicial de desarrollo o evolución. Alerta Naranja: Cuando se prevé que el evento adverso ocurra y su desarrollo pueda afectar a la población, medios de vida, sistemas productivos, accesibilidad a servicios básicos y otros.

## Ficha técnica

- **Capa original:** `geonode:municipios_alertariesgo_mdef_18022019`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_municipios_alertariesgo_mdef_18022019`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_municipios_alertariesgo_mdef_18022019)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 96
- **Extensión WGS84:** `[-69.574748, -22.25236, -62.260665, -10.313477]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_municipios_alertariesgo_mdef_18022019/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_municipios_alertariesgo_mdef_18022019) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_municipios_alertariesgo_mdef_18022019`).
[^metadata]: Metadatos de geonode:municipios_alertariesgo_mdef_18022019 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_municipios_alertariesgo_mdef_18022019/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_municipios_alertariesgo_mdef_18022019/datapackage.json`).
