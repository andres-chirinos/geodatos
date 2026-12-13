---
type: "Dataset"
title: "Declaración de Emergencia y Desastre Departamental en La Paz - 12 de febrero 2019, Bolivia"
description: "Información geoespacial de los municipios del departamento de La Paz que fueron afectados por el fenómeno del Niño, la Gobernación emitió la Resolución Nº 113/2019 que declaró situación de emergencia y desastre departamental, debido a los efectos de las intensas lluvias que provocaron el desborde d…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_municipios_desastre_lapaz13022019_338a3480"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_municipios_desastre_lapaz13022019_338a3480)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municipios_desastre_lapaz13022019_338a3480/metadata.json"
    title: "Metadatos de geonode:municipios_desastre_lapaz13022019_338a3480 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municipios_desastre_lapaz13022019_338a3480/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Declaración de Emergencia y Desastre Departamental en La Paz - 12 de febrero 2019, Bolivia"
    alt_label:
      - "geonode:municipios_desastre_lapaz13022019_338a3480"
      - "geodatosbolivia_planificacion_geobolivia_geonode_municipios_desastre_lapaz13022019_338a3480"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_municipios_desastre_lapaz13022019_338a3480/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 345929
      sha256: "cc53dbed23ffded9444362fa07b74c0a817a72389f2f6ca6bfe14291d5e98871"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_municipios_desastre_lapaz13022019_338a3480/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 742792
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_municipios_desastre_lapaz13022019_338a3480/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 71315
      sha256: "eab5a4f7d1a885fb74629d2225005d67e3b9ca1566b3f493f56db47094dbddd9"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municipios_desastre_lapaz13022019_338a3480/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municipios_desastre_lapaz13022019_338a3480/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municipios_desastre_lapaz13022019_338a3480/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.364394, -17.880641, -66.732113, -11.849681]
---

# Declaración de Emergencia y Desastre Departamental en La Paz - 12 de febrero 2019, Bolivia

Información geoespacial de los municipios del departamento de La Paz que fueron afectados por el fenómeno del Niño, la Gobernación emitió la Resolución Nº 113/2019 que declaró situación de emergencia y desastre departamental, debido a los efectos de las intensas lluvias que provocaron el desborde de ríos, deslizamientos de tierras, inundaciones y la pérdida de cultivos. Decisión tomada por el Comité Departamental de Reducción y Atención de Emergencias (CODERADE), esta resolución permite el uso de recursos económicos adicionales para enfrentar estas contingencias, se activó el Comité de Operaciones de Emergencia Departamental (COED), con la finalidad de establecer los mecanismos de prevención y ayuda a las regiones afectadas. Los 19 municipios declarados en desastre son: Tipuani, Guanay, Teoponte, Sorata, Colquencha, Luribay,Mecapaca, Palca, San Buenaventura, Ixiamas, Caranavi, Inquisivi, Quime, Ichoca, Curva, San Pedro de Curahuara, Papel Pampa, Aucapata y Pelechuco. Debido a los desastres naturales que afectaron a 7.268 familias, 176 viviendas fueron dañadas y 8.015 hectáreas de cultivos de papa, oca, cebada, haba, arveja, plátano, arroz y yuca que están en mal estado. Información obtenida de la Dirección Departamental de Alerta Temprana y Prevención de Riesgos del Gobierno Autónomo Departamental de La Paz, a fecha 13 de febrero del 2019.

## Ficha técnica

- **Capa original:** `geonode:municipios_desastre_lapaz13022019_338a3480`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_municipios_desastre_lapaz13022019_338a3480`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_municipios_desastre_lapaz13022019_338a3480)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 19
- **Extensión WGS84:** `[-69.364394, -17.880641, -66.732113, -11.849681]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municipios_desastre_lapaz13022019_338a3480/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_municipios_desastre_lapaz13022019_338a3480) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_municipios_desastre_lapaz13022019_338a3480`).
[^metadata]: Metadatos de geonode:municipios_desastre_lapaz13022019_338a3480 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municipios_desastre_lapaz13022019_338a3480/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municipios_desastre_lapaz13022019_338a3480/datapackage.json`).
