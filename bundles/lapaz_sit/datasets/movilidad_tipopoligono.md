---
type: "Dataset"
title: "tipoPoligono"
description: "Capa vectorial movilidad:tipoPoligono de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_movilidad_tipopoligono"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_movilidad_tipopoligono)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/movilidad_tipopoligono/metadata.json"
    title: "Metadatos de movilidad:tipoPoligono en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/movilidad_tipopoligono/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "tipoPoligono"
    alt_label:
      - "movilidad:tipoPoligono"
      - "geodatosbolivia_lapaz_sit_movilidad_tipopoligono"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_movilidad_tipopoligono/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 4344
      sha256: "c3046b9969ce513f5b6de3f161566660f27bec350134ea7c792a517c8e2924d9"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_movilidad_tipopoligono/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 6032
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_movilidad_tipopoligono/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 18874
      sha256: "9b88b66506a387409e8699b84d4a89ecf65db70c674fa565b2f474b41d44f66b"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/movilidad_tipopoligono/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/movilidad_tipopoligono/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/movilidad_tipopoligono/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.139638, -16.496618, -68.127879, -16.488917]
---

# tipoPoligono

Capa vectorial movilidad:tipoPoligono de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz archivada en Archive.org.

## Ficha técnica

- **Capa original:** `movilidad:tipoPoligono`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz](../services/lapaz_sit.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_movilidad_tipopoligono`](https://archive.org/details/geodatosbolivia_lapaz_sit_movilidad_tipopoligono)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 10
- **Extensión WGS84:** `[-68.139638, -16.496618, -68.127879, -16.488917]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/movilidad_tipopoligono/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_movilidad_tipopoligono) (`https://archive.org/details/geodatosbolivia_lapaz_sit_movilidad_tipopoligono`).
[^metadata]: Metadatos de movilidad:tipoPoligono en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/movilidad_tipopoligono/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/movilidad_tipopoligono/datapackage.json`).
