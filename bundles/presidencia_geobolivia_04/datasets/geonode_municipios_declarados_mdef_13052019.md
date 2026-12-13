---
type: "Dataset"
title: "Municipios Declarados en Emergencia y/o Desastre al 13 mayo 2019_ Bolivia"
description: "El mapa muestra los 123 municipios declarados en emergencia y desastre en el territorio nacional producto de las lluvias fuertes, 96 están en desastre y 27 en emergencia, en los 9 departamentos: La Paz, Beni, Cochabamba, Santa Cruz, Potosí, Chuquisaca, Tarija, Pando y Oruro. Sobre la base de los re…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_municipios_declarados_mdef_13052019"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_municipios_declarados_mdef_13052019)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_municipios_declarados_mdef_13052019/metadata.json"
    title: "Metadatos de geonode:municipios_declarados_mdef_13052019 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_municipios_declarados_mdef_13052019/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Municipios Declarados en Emergencia y/o Desastre al 13 mayo 2019_ Bolivia"
    alt_label:
      - "geonode:municipios_declarados_mdef_13052019"
      - "geodatosbolivia_presidencia_geobolivia_geonode_municipios_declarados_mdef_13052019"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_municipios_declarados_mdef_13052019/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3844971
      sha256: "9eb925d62ada252fb1280304296fe36ddb4f0b811cc560ef4538214e6c566a27"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_municipios_declarados_mdef_13052019/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 8657641
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_municipios_declarados_mdef_13052019/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 511327
      sha256: "52c6acf46fc40d44c154822b7df889244b7e940f8e2024aac7a4cd0d738ac7fc"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_municipios_declarados_mdef_13052019/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_municipios_declarados_mdef_13052019/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_municipios_declarados_mdef_13052019/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.468839, -22.882762, -58.870367, -10.313477]
---

# Municipios Declarados en Emergencia y/o Desastre al 13 mayo 2019_ Bolivia

El mapa muestra los 123 municipios declarados en emergencia y desastre en el territorio nacional producto de las lluvias fuertes, 96 están en desastre y 27 en emergencia, en los 9 departamentos: La Paz, Beni, Cochabamba, Santa Cruz, Potosí, Chuquisaca, Tarija, Pando y Oruro. Sobre la base de los reportes hidrológicos y complementando con los meteorológicos emitidos por el SENAMHI y SNHN, del día 09/05/2019, entre los días viernes 10 al lunes 13 de mayo del 2019, se analiza lo siguiente: Existe Riesgo por lluvias y tormentas eléctricas constantes, generaran la subida de caudales en ríos como el Coroico, Zongo, Boopi, Alto Beni, Tipuani, Mapiri, Rocha, Ichilo, Chapare, Ivirgazama, Chimore, Isiboro, Ichoa, Secure, Mamore, Ibare, Yacuma, Tijamuchi, Maniqui, Tahuamanu y Madre de Dios. Información obtenida del reporte diario nacional de alerta y afectación Nº 105 del Viceministerio de Defensa Civil al 13 de mayo de 2019.

## Ficha técnica

- **Capa original:** `geonode:municipios_declarados_mdef_13052019`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_municipios_declarados_mdef_13052019`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_municipios_declarados_mdef_13052019)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 122
- **Extensión WGS84:** `[-69.468839, -22.882762, -58.870367, -10.313477]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_municipios_declarados_mdef_13052019/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_municipios_declarados_mdef_13052019) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_municipios_declarados_mdef_13052019`).
[^metadata]: Metadatos de geonode:municipios_declarados_mdef_13052019 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_municipios_declarados_mdef_13052019/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_municipios_declarados_mdef_13052019/datapackage.json`).
