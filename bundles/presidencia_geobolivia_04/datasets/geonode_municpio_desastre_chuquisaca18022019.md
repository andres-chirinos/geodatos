---
type: "Dataset"
title: "Municipios en Zona de Desastre_ Departamento Chuquisaca a 18 febrero 2019_ Bolivia"
description: "El mapa muestra los 9 municipios declarados en Zona de Desastre en el Departamento de Chuquisaca hasta la fecha del 18 de febrero del presente, a consecuencia de los fenómenos naturales, principalmente las fuertes lluvias y riadas. Estos municipios son: Huacaya, Camargo, El Villar, Culpina, Las Car…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_municpio_desastre_chuquisaca18022019"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_municpio_desastre_chuquisaca18022019)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_municpio_desastre_chuquisaca18022019/metadata.json"
    title: "Metadatos de geonode:municpio_desastre_chuquisaca18022019 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_municpio_desastre_chuquisaca18022019/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Municipios en Zona de Desastre_ Departamento Chuquisaca a 18 febrero 2019_ Bolivia"
    alt_label:
      - "geonode:municpio_desastre_chuquisaca18022019"
      - "geodatosbolivia_presidencia_geobolivia_geonode_municpio_desastre_chuquisaca18022019"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_municpio_desastre_chuquisaca18022019/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 256805
      sha256: "044f9825d2313f4239effee9212a68c8083f32332489314dd2ee83afcf9e47f5"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_municpio_desastre_chuquisaca18022019/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 491240
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_municpio_desastre_chuquisaca18022019/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 63429
      sha256: "fec1c493835c1f4eb4d3fd188065d3ca86129e3a827a6e77c48fce6ffd17bdf4"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_municpio_desastre_chuquisaca18022019/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_municpio_desastre_chuquisaca18022019/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_municpio_desastre_chuquisaca18022019/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.441657, -21.517323, -63.405919, -19.058309]
---

# Municipios en Zona de Desastre_ Departamento Chuquisaca a 18 febrero 2019_ Bolivia

El mapa muestra los 9 municipios declarados en Zona de Desastre en el Departamento de Chuquisaca hasta la fecha del 18 de febrero del presente, a consecuencia de los fenómenos naturales, principalmente las fuertes lluvias y riadas. Estos municipios son: Huacaya, Camargo, El Villar, Culpina, Las Carreras, Villa Charcas, Yamparáez, Icla y Padilla, que tienen 184 comunidades y 7.159 familias damnificadas. Mientras que en los 15 municipios en emergencia existen 426 comunidades y 10.152 familias fueron afectadas, 7.565 hectáreas de terreno cultivables perdidos. La Gobernación de Chuquisaca cuenta con Bs 12 millones presupuestados para atender riesgos en 2019. Información obtenida del Gobierno Autónomo Departamental de Chuquisaca, a fecha 19 de febrero del 2019.

## Ficha técnica

- **Capa original:** `geonode:municpio_desastre_chuquisaca18022019`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_municpio_desastre_chuquisaca18022019`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_municpio_desastre_chuquisaca18022019)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 9
- **Extensión WGS84:** `[-65.441657, -21.517323, -63.405919, -19.058309]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_municpio_desastre_chuquisaca18022019/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_municpio_desastre_chuquisaca18022019) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_municpio_desastre_chuquisaca18022019`).
[^metadata]: Metadatos de geonode:municpio_desastre_chuquisaca18022019 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_municpio_desastre_chuquisaca18022019/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_municpio_desastre_chuquisaca18022019/datapackage.json`).
