---
type: "Dataset"
title: "Alerta de Riesgo de Inundación_ Deslizamiento_ Desbordes y Riadas por lluvias constantes 14 enero_ Bolivia 2019"
description: "La capa muestra los municipios con alerta de riesgo de inundación en el territorio nacional con alerta amarilla y naranja, sobre la base de los reportes hidro - meteorológicos emitido por el Senamhi, el día 13/01/2019, entre los días lunes 14 de enero del 2019, al miércoles 16 de enero del 2019, se…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_municipio_alerta_inundacion_012019"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_municipio_alerta_inundacion_012019)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_municipio_alerta_inundacion_012019/metadata.json"
    title: "Metadatos de geonode:municipio_alerta_inundacion_012019 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_municipio_alerta_inundacion_012019/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Alerta de Riesgo de Inundación_ Deslizamiento_ Desbordes y Riadas por lluvias constantes 14 enero_ Bolivia 2019"
    alt_label:
      - "geonode:municipio_alerta_inundacion_012019"
      - "geodatosbolivia_presidencia_geobolivia_geonode_municipio_alerta_inundacion_012019"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_municipio_alerta_inundacion_012019/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2187518
      sha256: "fc1ab7565306eb9fb2deb88279031482a624fa084df450f4b42d75ff9f46de6d"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_municipio_alerta_inundacion_012019/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 5494629
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_municipio_alerta_inundacion_012019/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 233633
      sha256: "b62a94ac2af44d6c95bbc3536b1f0ed80f6c812efc1a28afe23c2745cb377041"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_municipio_alerta_inundacion_012019/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_municipio_alerta_inundacion_012019/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_municipio_alerta_inundacion_012019/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.115222, -22.25236, -62.179371, -12.000007]
---

# Alerta de Riesgo de Inundación_ Deslizamiento_ Desbordes y Riadas por lluvias constantes 14 enero_ Bolivia 2019

La capa muestra los municipios con alerta de riesgo de inundación en el territorio nacional con alerta amarilla y naranja, sobre la base de los reportes hidro - meteorológicos emitido por el Senamhi, el día 13/01/2019, entre los días lunes 14 de enero del 2019, al miércoles 16 de enero del 2019, se analiza lo siguiente: Existe riesgo por lluvias y tormentas eléctricas moderadas y constantes, que generaran la subida de caudales en ríos como el Rocha, Ichilo, Chapare, Ivirgarzama, Chimore, Coroico, Zongo, Boopi, Alto Beni, Tipuani, Mapiri, Isiboro, Ichoa, Secure, Yacuma, Tijamuchi y Maniqui, Tupiza y San Juan del Oro, las cuales podría afectar a 62 municipios. Estos municipios pertenecen a los departamentos de: Beni, Cochabamba, Santa Cruz, La Paz, Chuquisaca, Potosí y Tarija. Existen 31 municipios en alerta amarilla y 31 en alerta naranja. Información obtenida del Boletín de Riesgo Nacional Nº 04/19 del Viceministerio de Defensa Civil, a 16 de enero del 2019.

## Ficha técnica

- **Capa original:** `geonode:municipio_alerta_inundacion_012019`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_municipio_alerta_inundacion_012019`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_municipio_alerta_inundacion_012019)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 62
- **Extensión WGS84:** `[-69.115222, -22.25236, -62.179371, -12.000007]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_municipio_alerta_inundacion_012019/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_municipio_alerta_inundacion_012019) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_municipio_alerta_inundacion_012019`).
[^metadata]: Metadatos de geonode:municipio_alerta_inundacion_012019 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_municipio_alerta_inundacion_012019/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_municipio_alerta_inundacion_012019/datapackage.json`).
