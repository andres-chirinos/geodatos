---
type: "Dataset"
title: "tipoPuntos"
description: "Capa vectorial movilidad:tipoPuntos de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "lapaz_sit"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_movilidad_tipopuntos"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_movilidad_tipopuntos)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/movilidad_tipopuntos/metadata.json"
    title: "Metadatos de movilidad:tipoPuntos en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/movilidad_tipopuntos/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "tipoPuntos"
    alt_label:
      - "movilidad:tipoPuntos"
      - "geodatosbolivia_lapaz_sit_movilidad_tipopuntos"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_movilidad_tipopuntos/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 4722
      sha256: "956ec86c236cee249385762ed45baece16847517ddddf181f1117a291dcbbabc"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_movilidad_tipopuntos/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 12186
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_movilidad_tipopuntos/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 17676
      sha256: "66625499054fa3d6f7a6293ef9438f75188a05a41c95130a69164ec65c4d7280"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/lapaz_sit.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/movilidad_tipopuntos/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/movilidad_tipopuntos/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/movilidad_tipopuntos/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.139345, -16.496941, -68.122353, -16.482605]
---

# tipoPuntos

Capa vectorial movilidad:tipoPuntos de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz archivada en Archive.org.

## Ficha técnica

- **Capa original:** `movilidad:tipoPuntos`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz](../services/lapaz_sit.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_movilidad_tipopuntos`](https://archive.org/details/geodatosbolivia_lapaz_sit_movilidad_tipopuntos)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 34
- **Extensión WGS84:** `[-68.139345, -16.496941, -68.122353, -16.482605]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/movilidad_tipopuntos/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_movilidad_tipopuntos) (`https://archive.org/details/geodatosbolivia_lapaz_sit_movilidad_tipopuntos`).
[^metadata]: Metadatos de movilidad:tipoPuntos en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/movilidad_tipopuntos/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/movilidad_tipopuntos/datapackage.json`).
