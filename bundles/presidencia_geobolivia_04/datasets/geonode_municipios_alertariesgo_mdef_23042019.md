---
type: "Dataset"
title: "Alerta de Riesgo de Inundación_ Deslizamiento_ Desbordes y Riadas por lluvias constantes 23 abril 2019_ Bolivia"
description: "La capa muestra los municipios con alerta de riesgo de inundación, deslizamiento, desbordes y riadas por lluvias constantes en el territorio nacional con categorías amarilla y naranja. Sobre la base de los reportes hidrológicos y complementando con los meteorológicos emitidos por el SENAMHI y SNHN,…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_municipios_alertariesgo_mdef_23042019"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_municipios_alertariesgo_mdef_23042019)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_municipios_alertariesgo_mdef_23042019/metadata.json"
    title: "Metadatos de geonode:municipios_alertariesgo_mdef_23042019 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_municipios_alertariesgo_mdef_23042019/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Alerta de Riesgo de Inundación_ Deslizamiento_ Desbordes y Riadas por lluvias constantes 23 abril 2019_ Bolivia"
    alt_label:
      - "geonode:municipios_alertariesgo_mdef_23042019"
      - "geodatosbolivia_presidencia_geobolivia_geonode_municipios_alertariesgo_mdef_23042019"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_municipios_alertariesgo_mdef_23042019/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3677275
      sha256: "7fb0d8dcda752b89f9877ddbb43a121bf8df385f42ccd35fddd725ce1292bfd8"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_municipios_alertariesgo_mdef_23042019/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 9385285
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_municipios_alertariesgo_mdef_23042019/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 527599
      sha256: "783bb4f764f0f1bdb5b2ac80ed32470abc2b97513460b8527d50b8e18da49992"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_municipios_alertariesgo_mdef_23042019/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_municipios_alertariesgo_mdef_23042019/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_municipios_alertariesgo_mdef_23042019/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.574748, -21.517323, -62.726254, -10.313477]
---

# Alerta de Riesgo de Inundación_ Deslizamiento_ Desbordes y Riadas por lluvias constantes 23 abril 2019_ Bolivia

La capa muestra los municipios con alerta de riesgo de inundación, deslizamiento, desbordes y riadas por lluvias constantes en el territorio nacional con categorías amarilla y naranja. Sobre la base de los reportes hidrológicos y complementando con los meteorológicos emitidos por el SENAMHI y SNHN, el día 03/04/2019, entre los días jueves 04 al lunes 29 de abril del 2019, se analiza lo siguiente: Existe Riesgo por lluvias y tormentas eléctricas constantes, generaran la subida de caudales en ríos como el Coroico, Zongo, Boopi, Alto Beni, Tipuani, Mapiri, Rocha, Ichilo, Chapare, Ivirgazama, Chimore, Isiboro, Ichoa, Secure, Mamore, Ibare, Yacuma, Tijamuchi, Maniqui, Tahuamanu y Madre de Dios. Las cuales podría afectar a 126 municipios en los 8 departamentos, existen 76 municipios en alerta amarilla y 50 alerta naranja. Información obtenida del reporte diario nacional de alerta y afectación Nº 87 del Viceministerio de Defensa Civil al 23 de abril de 2019. Alerta Amarilla: Cuando la proximidad de la ocurrencia de un evento adverso se encuentra en fase inicial de desarrollo o evolución. Alerta Naranja: Cuando se prevé que el evento adverso ocurra y su desarrollo pueda afectar a la población, medios de vida, sistemas productivos, accesibilidad a servicios básicos y otros.

## Ficha técnica

- **Capa original:** `geonode:municipios_alertariesgo_mdef_23042019`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_municipios_alertariesgo_mdef_23042019`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_municipios_alertariesgo_mdef_23042019)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 126
- **Extensión WGS84:** `[-69.574748, -21.517323, -62.726254, -10.313477]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_municipios_alertariesgo_mdef_23042019/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_municipios_alertariesgo_mdef_23042019) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_municipios_alertariesgo_mdef_23042019`).
[^metadata]: Metadatos de geonode:municipios_alertariesgo_mdef_23042019 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_municipios_alertariesgo_mdef_23042019/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_municipios_alertariesgo_mdef_23042019/datapackage.json`).
