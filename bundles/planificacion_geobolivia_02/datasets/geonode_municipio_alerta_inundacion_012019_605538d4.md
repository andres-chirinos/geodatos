---
type: "Dataset"
title: "Alerta de Riesgo de Inundación, Deslizamiento, Desbordes y Riadas por lluvias constantes 14 enero, Bolivia (2019)"
description: "La capa muestra los municipios con alerta de riesgo de inundación en el territorio nacional con alerta amarilla y naranja, sobre la base de los reportes hidro - meteorológicos emitido por el Senamhi, el día 13/01/2019, entre los días lunes 14 de enero del 2019, al miércoles 16 de enero del 2019, se…"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "planificacion_geobolivia"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_municipio_alerta_inundacion_012019_605538d4"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_municipio_alerta_inundacion_012019_605538d4)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municipio_alerta_inundacion_012019_605538d4/metadata.json"
    title: "Metadatos de geonode:municipio_alerta_inundacion_012019_605538d4 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municipio_alerta_inundacion_012019_605538d4/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Alerta de Riesgo de Inundación, Deslizamiento, Desbordes y Riadas por lluvias constantes 14 enero, Bolivia (2019)"
    alt_label:
      - "geonode:municipio_alerta_inundacion_012019_605538d4"
      - "geodatosbolivia_planificacion_geobolivia_geonode_municipio_alerta_inundacion_012019_605538d4"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_municipio_alerta_inundacion_012019_605538d4/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1846155
      sha256: "440875baa1ac7da429f70406fdfa483cb58c5f858fa572ec4ffc4ddc13e5f6b8"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_municipio_alerta_inundacion_012019_605538d4/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 5495488
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_municipio_alerta_inundacion_012019_605538d4/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 233633
      sha256: "b62a94ac2af44d6c95bbc3536b1f0ed80f6c812efc1a28afe23c2745cb377041"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/planificacion_geobolivia.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municipio_alerta_inundacion_012019_605538d4/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municipio_alerta_inundacion_012019_605538d4/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municipio_alerta_inundacion_012019_605538d4/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.115222, -22.25236, -62.179371, -12.000007]
---

# Alerta de Riesgo de Inundación, Deslizamiento, Desbordes y Riadas por lluvias constantes 14 enero, Bolivia (2019)

La capa muestra los municipios con alerta de riesgo de inundación en el territorio nacional con alerta amarilla y naranja, sobre la base de los reportes hidro - meteorológicos emitido por el Senamhi, el día 13/01/2019, entre los días lunes 14 de enero del 2019, al miércoles 16 de enero del 2019, se analiza lo siguiente: Existe riesgo por lluvias y tormentas eléctricas moderadas y constantes, que generaran la subida de caudales en ríos como el Rocha, Ichilo, Chapare, Ivirgarzama, Chimore, Coroico, Zongo, Boopi, Alto Beni, Tipuani, Mapiri, Isiboro, Ichoa, Secure, Yacuma, Tijamuchi y Maniqui, Tupiza y San Juan del Oro, las cuales podría afectar a 62 municipios. Estos municipios pertenecen a los departamentos de: Beni, Cochabamba, Santa Cruz, La Paz, Chuquisaca, Potosí y Tarija. Existen 31 municipios en alerta amarilla y 31 en alerta naranja. Información obtenida del Boletín de Riesgo Nacional Nº 04/19 del Viceministerio de Defensa Civil, a 16 de enero del 2019.

## Ficha técnica

- **Capa original:** `geonode:municipio_alerta_inundacion_012019_605538d4`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_municipio_alerta_inundacion_012019_605538d4`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_municipio_alerta_inundacion_012019_605538d4)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 62
- **Extensión WGS84:** `[-69.115222, -22.25236, -62.179371, -12.000007]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municipio_alerta_inundacion_012019_605538d4/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_municipio_alerta_inundacion_012019_605538d4) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_municipio_alerta_inundacion_012019_605538d4`).
[^metadata]: Metadatos de geonode:municipio_alerta_inundacion_012019_605538d4 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municipio_alerta_inundacion_012019_605538d4/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municipio_alerta_inundacion_012019_605538d4/datapackage.json`).
