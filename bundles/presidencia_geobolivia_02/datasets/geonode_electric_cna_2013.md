---
type: "Dataset"
title: "Disponibilidad de Servicios de Energía Eléctrica según el Censo Agropecuario 2013_ Bolivia"
description: "El mapa muestra la Disponibilidad de Servicio de Electricidad a nivel de Comunidades de Bolivia, en base a las preguntas 21 y 22 de la Boleta Censal de la Comunidad del Censo Agropecuario 2013, realizado por el Instituto Nacional de Estadística INE de septiembre a noviembre de 2013. En la comunidad…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_electric_cna_2013"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_electric_cna_2013)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_electric_cna_2013/metadata.json"
    title: "Metadatos de geonode:electric_cna_2013 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_electric_cna_2013/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Disponibilidad de Servicios de Energía Eléctrica según el Censo Agropecuario 2013_ Bolivia"
    alt_label:
      - "geonode:electric_cna_2013"
      - "geodatosbolivia_presidencia_geobolivia_geonode_electric_cna_2013"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_electric_cna_2013/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1378922
      sha256: "2ff36371c489a9c6c2c7b733fdea252564f1bc9c174a586b21431ec746993549"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_electric_cna_2013/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 9220948
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_electric_cna_2013/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 367524
      sha256: "ec6c79e72b5b55ec8c4726bfad5e014f785a1d8918b67bc4f5691ac708af7cdd"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_electric_cna_2013/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_electric_cna_2013/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_electric_cna_2013/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.555676, -22.851619, -57.564322, -9.678153]
---

# Disponibilidad de Servicios de Energía Eléctrica según el Censo Agropecuario 2013_ Bolivia

El mapa muestra la Disponibilidad de Servicio de Electricidad a nivel de Comunidades de Bolivia, en base a las preguntas 21 y 22 de la Boleta Censal de la Comunidad del Censo Agropecuario 2013, realizado por el Instituto Nacional de Estadística INE de septiembre a noviembre de 2013. En la comunidad, ¿las fuentes de energía eléctrica son… red pública trifásica/red pública monofásica/motor generador/panel solar? y ¿Qué tiempo disponen de energía eléctrica?. La información geográfica estadística del INE, no es parte de los catastros urbano o rural. La ubicación georeferenciada de las comunidades que conforman las unidades territoriales actuales o pasadas es exclusivamente referencial, por tanto no tiene vigencia legal toda vez que la Ley N° 339 clasifica a los límites entre unidades territoriales en precisos e imprecisos. Información procesada en base a datos enviados al Viceministerio de Electricidad y Energías Alternativas VMEEA por el Instituto Nacional de Estadística mediante nota: INE-DGE-DICIE-0751/16 del 19 de mayo de 2016.

## Ficha técnica

- **Capa original:** `geonode:electric_cna_2013`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_electric_cna_2013`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_electric_cna_2013)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 19201
- **Extensión WGS84:** `[-69.555676, -22.851619, -57.564322, -9.678153]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_electric_cna_2013/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_electric_cna_2013) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_electric_cna_2013`).
[^metadata]: Metadatos de geonode:electric_cna_2013 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_electric_cna_2013/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_electric_cna_2013/datapackage.json`).
