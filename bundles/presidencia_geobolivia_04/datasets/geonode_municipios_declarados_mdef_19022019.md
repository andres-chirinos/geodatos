---
type: "Dataset"
title: "Municipios Declarados en Emergencia y/o Desastre al 18 febrero 2019_ Bolivia"
description: "El mapa muestra los 54 municipios declarados en emergencia y desastre en el territorio nacional producto de las lluvias fuertes, 35 están en desastre y 19 en emergencia, en 8 departamentos: La Paz, Beni, Cochabamba, Santa Cruz, Potosí, Chuquisaca, Tarija y Oruro. Sobre la base de los reportes hidro…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_municipios_declarados_mdef_19022019"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_municipios_declarados_mdef_19022019)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_municipios_declarados_mdef_19022019/metadata.json"
    title: "Metadatos de geonode:municipios_declarados_mdef_19022019 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_municipios_declarados_mdef_19022019/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Municipios Declarados en Emergencia y/o Desastre al 18 febrero 2019_ Bolivia"
    alt_label:
      - "geonode:municipios_declarados_mdef_19022019"
      - "geodatosbolivia_presidencia_geobolivia_geonode_municipios_declarados_mdef_19022019"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_municipios_declarados_mdef_19022019/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2127908
      sha256: "1889d5be254a7e1f07de3443df9f824493a151ec6f4aa9a41f3a8704f5318b1d"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_municipios_declarados_mdef_19022019/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 4552616
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_municipios_declarados_mdef_19022019/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 194701
      sha256: "6fcbb193fc2076e51962003c81e468a0be0974ad49c46b586d653a5d9909b1ae"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_municipios_declarados_mdef_19022019/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_municipios_declarados_mdef_19022019/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_municipios_declarados_mdef_19022019/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.324452, -22.882762, -62.260665, -11.849681]
---

# Municipios Declarados en Emergencia y/o Desastre al 18 febrero 2019_ Bolivia

El mapa muestra los 54 municipios declarados en emergencia y desastre en el territorio nacional producto de las lluvias fuertes, 35 están en desastre y 19 en emergencia, en 8 departamentos: La Paz, Beni, Cochabamba, Santa Cruz, Potosí, Chuquisaca, Tarija y Oruro. Sobre la base de los reportes hidrológicos y complementando con los meteorológicos emitidos por el SENAMHI y SNHN, el día 18/02/2019, entre los días martes 19 al jueves 21 de febrero del 2019, se analiza lo siguiente: Existe riesgo por lluvias y tormentas eléctricas moderadas, generaran la subida de caudales en ríos como el rocha, ichilo, chapare, ivirgazama, chimore, coroico, zongo, boopi, alto beni, tipuani, mapiri, isiboro, ichoa, secure, mamore, ibare yacuma, tijamuchi y maniqui, madre de dios, cuevo, parapeti, tupiza y san juan del oro. Información obtenida del reporte diario nacional de alerta y afectación Nº 29 del Viceministerio de Defensa Civil a 19 de febrero de 2019.

## Ficha técnica

- **Capa original:** `geonode:municipios_declarados_mdef_19022019`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_municipios_declarados_mdef_19022019`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_municipios_declarados_mdef_19022019)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 54
- **Extensión WGS84:** `[-69.324452, -22.882762, -62.260665, -11.849681]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_municipios_declarados_mdef_19022019/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_municipios_declarados_mdef_19022019) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_municipios_declarados_mdef_19022019`).
[^metadata]: Metadatos de geonode:municipios_declarados_mdef_19022019 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_municipios_declarados_mdef_19022019/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_municipios_declarados_mdef_19022019/datapackage.json`).
