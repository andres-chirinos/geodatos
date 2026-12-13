---
type: "Dataset"
title: "Alerta de Riesgo de Inundación_ Deslizamiento_ Desbordes y Riadas por lluvias constantes 05 febrero_ Bolivia 2019"
description: "El mapa muestra los municipios con alerta de riesgo de inundación, deslizamiento, desbordes y riadas por lluvias constantes en el territorio nacional con categorías amarilla, naranja y roja, sobre la base de los reportes hidrológicos y complementando con los meteorológicos emitidos por el SENAMHI y…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_municipios_alertariesgo_mdef_06022019"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_municipios_alertariesgo_mdef_06022019)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_municipios_alertariesgo_mdef_06022019/metadata.json"
    title: "Metadatos de geonode:municipios_alertariesgo_mdef_06022019 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_municipios_alertariesgo_mdef_06022019/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Alerta de Riesgo de Inundación_ Deslizamiento_ Desbordes y Riadas por lluvias constantes 05 febrero_ Bolivia 2019"
    alt_label:
      - "geonode:municipios_alertariesgo_mdef_06022019"
      - "geodatosbolivia_presidencia_geobolivia_geonode_municipios_alertariesgo_mdef_06022019"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_municipios_alertariesgo_mdef_06022019/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3944001
      sha256: "5f96a1f1ac23a5a21f9478b28c0459a7d9e99156d237c0062a87dcffdd514da3"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_municipios_alertariesgo_mdef_06022019/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 9571718
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_municipios_alertariesgo_mdef_06022019/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 584115
      sha256: "44563cc8cfaa25165438e390216c7e8a24f5440fd4037790a97a9a98f849e708"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_municipios_alertariesgo_mdef_06022019/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_municipios_alertariesgo_mdef_06022019/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_municipios_alertariesgo_mdef_06022019/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.574748, -22.906568, -62.179371, -10.313477]
---

# Alerta de Riesgo de Inundación_ Deslizamiento_ Desbordes y Riadas por lluvias constantes 05 febrero_ Bolivia 2019

El mapa muestra los municipios con alerta de riesgo de inundación, deslizamiento, desbordes y riadas por lluvias constantes en el territorio nacional con categorías amarilla, naranja y roja, sobre la base de los reportes hidrológicos y complementando con los meteorológicos emitidos por el SENAMHI y SNHN, el día 02/02/2019 los días domingo 03 febrero al martes 05 de febrero del 2019, se analiza lo siguiente: Existe riesgo por lluvias y tormentas eléctricas moderadas y fuertes, que generaran la subida de caudales en ríos como: Rocha, Ichilo, Chapare, Ivirgarzama, Chimore, Coroico, Zongo, Boopi, Alto Beni, Tipuani, Mapiri, Isiboro, Ichoa, Secure, Mamore, Ibare, Yacuma, Tijamuchi y Maniqui, Madre de dios, Cuevo, Parapeti, Tupiza y San Juan del oro, las cuales podría afectar a 126 municipios en los 9 departamentos, existen 51 municipios en alerta amarilla, 64 alerta naranja y 11 alerta roja. Información obtenida del reporte diario nacional de alerta de riesgos y afectación SINAGER-SAT Nº 17 del Viceministerio de Defensa Civil, a 05 de febrero del 2019. Alerta Amarilla: Cuando la proximidad de la ocurrencia de un evento adverso se encuentra en fase inicial de desarrollo o evolución. Alerta Naranja: Cuando se prevé que el evento adverso ocurra y su desarrollo pueda afectar a la población, medios de vida, sistemas productivos, accesibilidad a servicios básicos y otros. Alerta Roja: Cuando se ha confirmado la presencia del evento adverso y por su magnitud o intensidad puede afectar y causar daños a la población, medios de vida, sistemas productivos, accesibilidad, servicios y otros.

## Ficha técnica

- **Capa original:** `geonode:municipios_alertariesgo_mdef_06022019`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_municipios_alertariesgo_mdef_06022019`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_municipios_alertariesgo_mdef_06022019)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 126
- **Extensión WGS84:** `[-69.574748, -22.906568, -62.179371, -10.313477]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_municipios_alertariesgo_mdef_06022019/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_municipios_alertariesgo_mdef_06022019) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_municipios_alertariesgo_mdef_06022019`).
[^metadata]: Metadatos de geonode:municipios_alertariesgo_mdef_06022019 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_municipios_alertariesgo_mdef_06022019/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_municipios_alertariesgo_mdef_06022019/datapackage.json`).
