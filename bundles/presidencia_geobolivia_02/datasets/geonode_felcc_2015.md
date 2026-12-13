---
type: "Dataset"
title: "Fuerza Especial de Lucha Contra el Crimen (FELCC) 2015, Bolivia"
description: "El mapa muestra información de las direcciones departamentales de la Fuerza Especial de Lucha Contra el Crimen (FELCC) que se localizan en el territorio nacional, la FELCC es el organismo especializado de la policía nacional encargada de la prevención e investigación de delitos. Esta información fu…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_felcc_2015"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_felcc_2015)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_felcc_2015/metadata.json"
    title: "Metadatos de geonode:felcc_2015 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_felcc_2015/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Fuerza Especial de Lucha Contra el Crimen (FELCC) 2015, Bolivia"
    alt_label:
      - "geonode:felcc_2015"
      - "geodatosbolivia_presidencia_geobolivia_geonode_felcc_2015"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_felcc_2015/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 4808
      sha256: "a5a5de594bfcda7c8bb62c06f4cb85ccb4e0a33f7079a4dc7372b9276c8f0b67"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_felcc_2015/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 6175
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_felcc_2015/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 20225
      sha256: "7ab3ce4b91ac8033c2d4bb3360326b0449c56762de91e7a9686e7e2ae2fb14a6"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_felcc_2015/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_felcc_2015/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_felcc_2015/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.75659, -21.53318, -63.18136, -11.01353]
---

# Fuerza Especial de Lucha Contra el Crimen (FELCC) 2015, Bolivia

El mapa muestra información de las direcciones departamentales de la Fuerza Especial de Lucha Contra el Crimen (FELCC) que se localizan en el territorio nacional, la FELCC es el organismo especializado de la policía nacional encargada de la prevención e investigación de delitos.  Esta información fue proporcionada por "Alianza Libres Sin Violencia" que es una iniciativa interinstitucional conformada por más de 50 organizaciones e instituciones de la sociedad civil que tienen un trabajo continuo a favor de los derechos de las mujeres bolivianas. Amparada en la Ley N°348 “Ley Integral Garantizar a las Mujeres Una Vida Libre de Violencia”, en la Ley N° 263 “Ley Integral Contra la Trata y Tráfico de Personas” y en otras normativas nacionales vigentes, la Alianza Libres Sin Violencia desde la participación de la sociedad civil activa, vigila el cumplimiento efectivo del derecho de las mujeres a acceder a justicia y a servicios públicos de calidad en casos de violencia hacia las mujeres y trata de personas en Bolivia.

## Ficha técnica

- **Capa original:** `geonode:felcc_2015`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_felcc_2015`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_felcc_2015)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 12
- **Extensión WGS84:** `[-68.75659, -21.53318, -63.18136, -11.01353]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_felcc_2015/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_felcc_2015) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_felcc_2015`).
[^metadata]: Metadatos de geonode:felcc_2015 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_felcc_2015/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_felcc_2015/datapackage.json`).
