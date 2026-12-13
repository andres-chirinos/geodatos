---
type: "Dataset"
title: "Referendo de Cartas Orgánicas y Estatutos Autonómicos en 10 Entidades Territoriales en Mayo, Bolivia (2019)"
description: "Información geoespacial de los 10 municipios que este 26 de mayo del presente año, participaran en sus referendos autonómicos, según los 5 Tribunales Electorales Departamentales las personas habilitadas son: 75.743, Es el sexto referendo autonómico que se efectuará en el país, después de los que se…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_municipios_referendu_autonomico052019_140f02df"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_municipios_referendu_autonomico052019_140f02df)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municipios_referendu_autonomico052019_140f02df/metadata.json"
    title: "Metadatos de geonode:municipios_referendu_autonomico052019_140f02df en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municipios_referendu_autonomico052019_140f02df/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Referendo de Cartas Orgánicas y Estatutos Autonómicos en 10 Entidades Territoriales en Mayo, Bolivia (2019)"
    alt_label:
      - "geonode:municipios_referendu_autonomico052019_140f02df"
      - "geodatosbolivia_planificacion_geobolivia_geonode_municipios_referendu_autonomico052019_140f02df"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_municipios_referendu_autonomico052019_140f02df/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 395227
      sha256: "fa72be02f8dd1c9bb9af10138ec4b2758eb4b453bc4a8c18c71b2cbcd1f58c4f"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_municipios_referendu_autonomico052019_140f02df/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 763718
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_municipios_referendu_autonomico052019_140f02df/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 65704
      sha256: "27c2e0d60ead31bb30212e69dc27801e7906b96a324501d97246de08e7d1e01f"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municipios_referendu_autonomico052019_140f02df/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municipios_referendu_autonomico052019_140f02df/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municipios_referendu_autonomico052019_140f02df/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.364394, -19.88671, -62.323506, -14.497991]
---

# Referendo de Cartas Orgánicas y Estatutos Autonómicos en 10 Entidades Territoriales en Mayo, Bolivia (2019)

Información geoespacial de los 10 municipios que este 26 de mayo del presente año, participaran en sus referendos autonómicos, según los 5 Tribunales Electorales Departamentales las personas habilitadas son: 75.743, Es el sexto referendo autonómico que se efectuará en el país, después de los que se llevaron a cabo en septiembre de 2015, noviembre de 2016, julio de 2017 y en agosto y noviembre de 2018. La población acudirán por la vigencia o no de sus cartas orgánicas y son: Tres municipios de La Paz (Cajuata, Sorata y Pelechuco); cuatro de Santa Cruz (San Juan, San Julián, Mairana y Comarapa); Alcalá de Chuquisaca y Chuquihuta de Potosí. Mientras que en Salinas de Garci Mendoza, Oruro, votarán por su Estatuto Autonómico Indígena Originario Campesino. Con 378 mesas de sufragio, a cargo de 1.134 jurados mujeres y 1.134 varones, se llevará adelante la jornada electoral en estos municipios. Las cartas orgánicas municipales son un mandato directo de visión y misión para el alcalde, son un pacto o contrato social entre la población y el Gobierno Municipal, las cartas fueron elaboradas con participación de los sectores. Información obtenida del Órgano Electoral Plurinacional de Bolivia a mayo del 2019.

## Ficha técnica

- **Capa original:** `geonode:municipios_referendu_autonomico052019_140f02df`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_municipios_referendu_autonomico052019_140f02df`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_municipios_referendu_autonomico052019_140f02df)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 10
- **Extensión WGS84:** `[-69.364394, -19.88671, -62.323506, -14.497991]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municipios_referendu_autonomico052019_140f02df/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_municipios_referendu_autonomico052019_140f02df) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_municipios_referendu_autonomico052019_140f02df`).
[^metadata]: Metadatos de geonode:municipios_referendu_autonomico052019_140f02df en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municipios_referendu_autonomico052019_140f02df/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municipios_referendu_autonomico052019_140f02df/datapackage.json`).
