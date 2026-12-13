---
type: "Dataset"
title: "Plan Director Cuenca Río Pilcomayo - Proyectos Agropecuarios_ Bolivia"
description: "El mapa muestra los 357 proyectos agropecuarios realizados en el Cuenca del Río Pilcomayo ubicado en los departamentos: Oruro, Potosí, Chuquisaca y Tarija, desde 2007 al 2017, son parte del Programa Empoderar del Viceministerio de Desarrollo Rural y Agropecuario (VDRA), los tipos de producción son:…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_cpilcomayo_agropecuario"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_cpilcomayo_agropecuario)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cpilcomayo_agropecuario/metadata.json"
    title: "Metadatos de geonode:cpilcomayo_agropecuario en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cpilcomayo_agropecuario/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Pilcomayo - Proyectos Agropecuarios_ Bolivia"
    alt_label:
      - "geonode:cpilcomayo_agropecuario"
      - "geodatosbolivia_presidencia_geobolivia_geonode_cpilcomayo_agropecuario"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_cpilcomayo_agropecuario/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 48616
      sha256: "f00fcc2d9ea3f55479f3e7fbc38eaf151d9a73c6c428f8b63d5fa6acdf5ee8fa"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_cpilcomayo_agropecuario/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 237727
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_cpilcomayo_agropecuario/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 65823
      sha256: "2e2a0bf5add3d9892307c54ad71e3f8cc995a850a27a6ee343ac737fa8f4528a"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cpilcomayo_agropecuario/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cpilcomayo_agropecuario/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cpilcomayo_agropecuario/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.52961, -22.0884, -63.250618, -19.08255]
---

# Plan Director Cuenca Río Pilcomayo - Proyectos Agropecuarios_ Bolivia

El mapa muestra los 357 proyectos agropecuarios realizados en el Cuenca del Río Pilcomayo ubicado en los departamentos: Oruro, Potosí, Chuquisaca y Tarija, desde 2007 al 2017, son parte del Programa Empoderar del Viceministerio de Desarrollo Rural y Agropecuario (VDRA), los tipos de producción son: Agrario, Apicultor, Avicultor, Floricultura, Pecuario, Piscicultor, Electrificación, Saneamiento, Riego, Vial y otros. Información obtenida del Viceministerio de Recursos Hídricos y Riego, ha noviembre del 2017.

## Ficha técnica

- **Capa original:** `geonode:cpilcomayo_agropecuario`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_cpilcomayo_agropecuario`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_cpilcomayo_agropecuario)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 357
- **Extensión WGS84:** `[-66.52961, -22.0884, -63.250618, -19.08255]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cpilcomayo_agropecuario/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_cpilcomayo_agropecuario) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_cpilcomayo_agropecuario`).
[^metadata]: Metadatos de geonode:cpilcomayo_agropecuario en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cpilcomayo_agropecuario/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cpilcomayo_agropecuario/datapackage.json`).
