---
type: "Dataset"
title: "Fuerza Especial de Lucha Contra el Crimen (FELCC) 2015, Bolivia"
description: "Información geoespacial de las direcciones departamentales de la Fuerza Especial de Lucha Contra el Crimen (FELCC) que se localizan en el territorio nacional, la FELCC es el organismo especializado de la policía nacional encargada de la prevención e investigación de delitos. Esta información fue pr…"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "planificacion_geobolivia"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_felcc_2015_a3916e8c"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_felcc_2015_a3916e8c)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_felcc_2015_a3916e8c/metadata.json"
    title: "Metadatos de geonode:felcc_2015_a3916e8c en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_felcc_2015_a3916e8c/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Fuerza Especial de Lucha Contra el Crimen (FELCC) 2015, Bolivia"
    alt_label:
      - "geonode:felcc_2015_a3916e8c"
      - "geodatosbolivia_planificacion_geobolivia_geonode_felcc_2015_a3916e8c"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_felcc_2015_a3916e8c/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 4899
      sha256: "be9206fba8cf3546e0bac33eb10a7ebb93dbc11865cc3be4868a73a01a234a14"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_felcc_2015_a3916e8c/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 6334
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_felcc_2015_a3916e8c/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 20225
      sha256: "7ab3ce4b91ac8033c2d4bb3360326b0449c56762de91e7a9686e7e2ae2fb14a6"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/planificacion_geobolivia.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_felcc_2015_a3916e8c/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_felcc_2015_a3916e8c/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_felcc_2015_a3916e8c/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.75659, -21.53318, -63.18136, -11.01353]
---

# Fuerza Especial de Lucha Contra el Crimen (FELCC) 2015, Bolivia

Información geoespacial de las direcciones departamentales de la Fuerza Especial de Lucha Contra el Crimen (FELCC) que se localizan en el territorio nacional, la FELCC es el organismo especializado de la policía nacional encargada de la prevención e investigación de delitos. Esta información fue proporcionada por "Alianza Libres Sin Violencia" que es una iniciativa interinstitucional conformada por más de 50 organizaciones e instituciones de la sociedad civil que tienen un trabajo continuo a favor de los derechos de las mujeres bolivianas. Amparada en la Ley N°348 “Ley Integral Garantizar a las Mujeres Una Vida Libre de Violencia”, en la Ley N° 263 “Ley Integral Contra la Trata y Tráfico de Personas” y en otras normativas nacionales vigentes, la Alianza Libres Sin Violencia desde la participación de la sociedad civil activa, vigila el cumplimiento efectivo del derecho de las mujeres a acceder a justicia y a servicios públicos de calidad en casos de violencia hacia las mujeres y trata de personas en Bolivia.

## Ficha técnica

- **Capa original:** `geonode:felcc_2015_a3916e8c`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_felcc_2015_a3916e8c`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_felcc_2015_a3916e8c)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 12
- **Extensión WGS84:** `[-68.75659, -21.53318, -63.18136, -11.01353]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_felcc_2015_a3916e8c/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_felcc_2015_a3916e8c) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_felcc_2015_a3916e8c`).
[^metadata]: Metadatos de geonode:felcc_2015_a3916e8c en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_felcc_2015_a3916e8c/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_felcc_2015_a3916e8c/datapackage.json`).
