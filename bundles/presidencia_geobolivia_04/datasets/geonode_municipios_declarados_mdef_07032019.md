---
type: "Dataset"
title: "Municipios Declarados en Emergencia y/o Desastre al 07 marzo 2019_ Bolivia"
description: "El mapa muestra los 65 municipios declarados en emergencia y desastre en el territorio nacional producto de las lluvias fuertes, 44 están en desastre y 21 en emergencia, en los 9 departamentos: La Paz, Beni, Cochabamba, Santa Cruz, Potosí, Chuquisaca, Tarija, Pando y Oruro. Sobre la base de los rep…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_municipios_declarados_mdef_07032019"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_municipios_declarados_mdef_07032019)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_municipios_declarados_mdef_07032019/metadata.json"
    title: "Metadatos de geonode:municipios_declarados_mdef_07032019 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_municipios_declarados_mdef_07032019/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Municipios Declarados en Emergencia y/o Desastre al 07 marzo 2019_ Bolivia"
    alt_label:
      - "geonode:municipios_declarados_mdef_07032019"
      - "geodatosbolivia_presidencia_geobolivia_geonode_municipios_declarados_mdef_07032019"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_municipios_declarados_mdef_07032019/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2469327
      sha256: "b722d7b681e34f51f7b0abe0620be04cd17183a06e0ae90e01c9a1ece8cc95d2"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_municipios_declarados_mdef_07032019/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 5281757
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_municipios_declarados_mdef_07032019/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 222591
      sha256: "931356deade3c27a6732289d552c18fe83b513126a4661c30c4a1e5b9ae9bd7d"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_municipios_declarados_mdef_07032019/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_municipios_declarados_mdef_07032019/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_municipios_declarados_mdef_07032019/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.324452, -22.882762, -62.260665, -10.313477]
---

# Municipios Declarados en Emergencia y/o Desastre al 07 marzo 2019_ Bolivia

El mapa muestra los 65 municipios declarados en emergencia y desastre en el territorio nacional producto de las lluvias fuertes, 44 están en desastre y 21 en emergencia, en los 9 departamentos: La Paz, Beni, Cochabamba, Santa Cruz, Potosí, Chuquisaca, Tarija, Pando y Oruro. Sobre la base de los reportes hidrológicos y complementando con los meteorológicos emitidos por el SENAMHI y SNHN, el día 06/03/2019, entre los días jueves 07 al domingo 10 de marzo del 2019, se analiza lo siguiente: Existe Riesgo por lluvias y tormentas eléctricas constantes, generaran la subida de caudales en ríos como el Coroico, Zongo, Boopi, Alto Beni, Tipuani, Mapiri, Rocha, Ichilo, Chapare, Ivirgazama, Chimore, Isiboro, Ichoa, Secure, Mamore, Ibare, Yacuma, Tijamuchi, Maniqui, Tahuamanu y Madre de Dios. Información obtenida del reporte diario nacional de alerta y afectación Nº 42 del Viceministerio de Defensa Civil a 07 de marzo de 2019.

## Ficha técnica

- **Capa original:** `geonode:municipios_declarados_mdef_07032019`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_municipios_declarados_mdef_07032019`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_municipios_declarados_mdef_07032019)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 65
- **Extensión WGS84:** `[-69.324452, -22.882762, -62.260665, -10.313477]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_municipios_declarados_mdef_07032019/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_municipios_declarados_mdef_07032019) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_municipios_declarados_mdef_07032019`).
[^metadata]: Metadatos de geonode:municipios_declarados_mdef_07032019 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_municipios_declarados_mdef_07032019/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_municipios_declarados_mdef_07032019/datapackage.json`).
