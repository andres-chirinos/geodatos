---
type: "Dataset"
title: "Municipios Declarados en Emergencia y/o Desastre al 27 febrero 2019_ Bolivia"
description: "El mapa muestra los 61 municipios declarados en emergencia y desastre en el territorio nacional producto de las lluvias fuertes, 40 están en desastre y 21 en emergencia, en los 9 departamentos: La Paz, Beni, Cochabamba, Santa Cruz, Potosí, Chuquisaca, Tarija, Pando y Oruro. Sobre la base de los rep…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_municipios_declarados_mdef_27022019"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_municipios_declarados_mdef_27022019)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_municipios_declarados_mdef_27022019/metadata.json"
    title: "Metadatos de geonode:municipios_declarados_mdef_27022019 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_municipios_declarados_mdef_27022019/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Municipios Declarados en Emergencia y/o Desastre al 27 febrero 2019_ Bolivia"
    alt_label:
      - "geonode:municipios_declarados_mdef_27022019"
      - "geodatosbolivia_presidencia_geobolivia_geonode_municipios_declarados_mdef_27022019"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_municipios_declarados_mdef_27022019/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2351993
      sha256: "d3cefd7f2cafda670743eac067ae6829988d6777f9d9c6d5826ba4b9e3e9658d"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_municipios_declarados_mdef_27022019/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 5064006
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_municipios_declarados_mdef_27022019/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 214153
      sha256: "3d13003e18f68b4d82da3470eb06ae877bfca53b780fa9dd5be35a2625ad4701"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_municipios_declarados_mdef_27022019/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_municipios_declarados_mdef_27022019/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_municipios_declarados_mdef_27022019/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.324452, -22.882762, -62.260665, -10.313477]
---

# Municipios Declarados en Emergencia y/o Desastre al 27 febrero 2019_ Bolivia

El mapa muestra los 61 municipios declarados en emergencia y desastre en el territorio nacional producto de las lluvias fuertes, 40 están en desastre y 21 en emergencia, en los 9 departamentos: La Paz, Beni, Cochabamba, Santa Cruz, Potosí, Chuquisaca, Tarija, Pando y Oruro. Sobre la base de los reportes hidrológicos y complementando con los meteorológicos emitidos por el SENAMHI y SNHN, el día 25/02/2019, entre los días miércoles 27 de febrero al viernes 01 de marzo del 2019, se analiza lo siguiente: Existe riesgo por lluvias y tormentas eléctricas fuertes a moderadas, generaran la subida de caudales en ríos como el coroico, zongo, boopi, alto beni, tipuani mapiri, rocha, ichilo, chapare, ivirgazama, chimore, isiboro, ichoa, secure, mamore, ibare yacuma, tijamuchi y maniqui, madre de dios, san juan del oro y pilcomayo. Información obtenida del reporte diario nacional de alerta y afectación Nº 34 del Viceministerio de Defensa Civil a 27 de febrero de 2019.

## Ficha técnica

- **Capa original:** `geonode:municipios_declarados_mdef_27022019`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_municipios_declarados_mdef_27022019`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_municipios_declarados_mdef_27022019)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 61
- **Extensión WGS84:** `[-69.324452, -22.882762, -62.260665, -10.313477]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_municipios_declarados_mdef_27022019/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_municipios_declarados_mdef_27022019) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_municipios_declarados_mdef_27022019`).
[^metadata]: Metadatos de geonode:municipios_declarados_mdef_27022019 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_municipios_declarados_mdef_27022019/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_municipios_declarados_mdef_27022019/datapackage.json`).
